import time
import matplotlib.pyplot as plt
import numpy as np
import streamlit as st

st.set_page_config(page_title="Lilies for CeeCee", page_icon="🥺", layout="centered")

PASSCODE = "ceecee123"

DRAMATIC_THEMES = {
    "Midnight Gold": {
        "bg": "#07070A",
        "halo": "#F6C90E",
        "stem": "#2E5A36",
        "petal_a": "#FFFDF7",
        "petal_b": "#E6D5B8",
        "vein": "#C99E48",
        "stamen": "#FFB703",
        "tip": "#FB8500",
        "caption_color": "#FFD166",
    },
    "Emerald & Amber": {
        "bg": "#060908",
        "halo": "#52B788",
        "stem": "#2D6A4F",
        "petal_a": "#F8F9FA",
        "petal_b": "#B7E4C7",
        "vein": "#40916C",
        "stamen": "#FFB703",
        "tip": "#F77F00",
        "caption_color": "#95D5B2",
    },
    "Royal Violet & Gold": {
        "bg": "#08060E",
        "halo": "#9D4EDD",
        "stem": "#3A6B4C",
        "petal_a": "#EDE0FF",
        "petal_b": "#C77DFF",
        "vein": "#7B2CBF",
        "stamen": "#FFD166",
        "tip": "#FF9E00",
        "caption_color": "#E0AAFF",
    },
}

SECRET_NOTE = (
    "Hey CeeCee 🥺✨,\n\n"
    "I wanted to make you something small just to see you smile 😊💛. Even a few lines of "
    "code feel worth it when they’re for you 💻🥰. Thank you soo soo muchh for being so "
    "there for me, warm, and easy to laugh with—you genuinely make my days better without "
    "even trying and you are the BEST!! 🌟🙌🥺\n\n"
    "Whatever life throws at us, I’ve always got your back and ill always be here for "
    "you!!! I love you so much my babyyy!! 🥰❤️🥺"
)

if "unlocked" not in st.session_state:
    st.session_state.unlocked = False

if not st.session_state.unlocked:
    st.markdown(
        """
        <div style="text-align:center; padding: 1.4rem 0 0.6rem 0;">
            <h2 style="
                font-size: 1.85rem;
                font-weight: 900;
                background: linear-gradient(90deg, #F6C90E, #FFB703, #7AE582, #FFD166);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                margin-bottom: 0.35rem;
            ">
                Secret Lily Vault 🔐🥺
            </h2>
            <p style="color:#B8B8C8; font-size:0.98rem; margin:0 0 1rem 0;">
                Enter the passcode to open your surprise ✨💛
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    entered_code = st.text_input("Passcode 🔑", type="password", placeholder="Type the passcode...")
    st.markdown("<div style='height: 0.45rem;'></div>", unsafe_allow_html=True)
    unlock_clicked = st.button("Unlock Surprise 🔓✨", use_container_width=True)

    if unlock_clicked:
        if entered_code.strip() == PASSCODE:
            st.session_state.unlocked = True
            st.rerun()
        else:
            st.error("Hmm not quite 🥺 Try again my love!")
    st.stop()


@st.cache_data(show_spinner=False)
def _cached_twin_lilies(mood_name):
    theme = DRAMATIC_THEMES[mood_name]

    def single_lily(cx, cy, scale, alpha_mult, seed):
        rng = np.random.default_rng(seed)
        xs, ys, colors, sizes, alphas = [], [], [], [], []

        stem_bottom = cy - 1.38 * scale
        sy = np.linspace(stem_bottom, cy - 0.04 * scale, 110)
        sx = cx + (0.04 * scale) * np.sin(2.5 * ((sy - cy) / max(scale, 0.1)) + 0.6) + rng.normal(
            0, 0.007 * scale, size=110
        )
        xs.append(sx)
        ys.append(sy)
        colors.append(np.full(110, theme["stem"]))
        sizes.append(np.linspace(16 * scale, 7 * scale, 110))
        alphas.append(np.full(110, 0.88 * alpha_mult))

        t = np.linspace(0, 1, 44)
        u = np.linspace(-1, 1, 10)
        T, U = np.meshgrid(t, u)
        T_flat = T.ravel()
        U_flat = U.ravel()

        angles = np.linspace(0, 2 * np.pi, 6, endpoint=False) + np.pi / 6

        for idx, angle in enumerate(angles):
            width = 0.40 * (np.sin(np.pi * (T_flat ** 0.68)) ** 1.15) * (1 - 0.18 * T_flat)
            radial = 0.08 + 1.02 * T_flat - 0.08 * (T_flat ** 3)
            curl_offset = 0.10 * (T_flat ** 2.4) * np.sign(U_flat)

            lx = radial * scale
            ly = (U_flat * width + curl_offset) * scale

            cos_a, sin_a = np.cos(angle), np.sin(angle)
            rx = cx + cos_a * lx - sin_a * ly + rng.normal(0, 0.004 * scale, size=len(lx))
            ry = cy + sin_a * lx + cos_a * ly + rng.normal(0, 0.004 * scale, size=len(lx))

            base_col = theme["petal_a"] if idx % 2 == 0 else theme["petal_b"]
            xs.append(rx)
            ys.append(ry)
            colors.append(np.full(len(rx), base_col))
            sizes.append(rng.uniform(6 * scale, 16 * scale, size=len(rx)))
            alphas.append(np.full(len(rx), 0.88 * alpha_mult))

            for v_offset in (-0.35, 0.0, 0.35):
                vt = np.linspace(0.08, 0.94, 26)
                vw = v_offset * 0.34 * (np.sin(np.pi * (vt ** 0.68)) ** 1.15)
                vr = 0.08 + 1.02 * vt - 0.08 * (vt ** 3)
                vx = cx + cos_a * (vr * scale) - sin_a * (vw * scale)
                vy = cy + sin_a * (vr * scale) + cos_a * (vw * scale)
                xs.append(vx)
                ys.append(vy)
                colors.append(np.full(len(vx), theme["vein"]))
                sizes.append(np.full(len(vx), 6 * scale))
                alphas.append(np.full(len(vx), 0.72 * alpha_mult))

        for k, angle in enumerate(angles):
            st_angle = angle + (0.16 if k % 2 == 0 else -0.16)
            st_len = (0.54 if k % 2 == 0 else 0.46) * scale
            st_t = np.linspace(0, 1, 22)
            curve = 0.07 * scale * (st_t ** 2)
            sx_line = cx + st_len * st_t * np.cos(st_angle) - curve * np.sin(st_angle)
            sy_line = cy + st_len * st_t * np.sin(st_angle) + curve * np.cos(st_angle)

            xs.append(sx_line)
            ys.append(sy_line)
            colors.append(np.full(len(sx_line), theme["stamen"]))
            sizes.append(np.linspace(7 * scale, 14 * scale, len(sx_line)))
            alphas.append(np.full(len(sx_line), 0.94 * alpha_mult))

            xs.append(np.array([sx_line[-1]]))
            ys.append(np.array([sy_line[-1]]))
            colors.append(np.array([theme["tip"]]))
            sizes.append(np.array([48.0 * scale]))
            alphas.append(np.array([1.0 * alpha_mult]))

        xs.append(cx + rng.normal(0, 0.032 * scale, size=36))
        ys.append(cy + rng.normal(0, 0.032 * scale, size=36))
        colors.append(np.full(36, theme["stamen"]))
        sizes.append(rng.uniform(12 * scale, 28 * scale, size=36))
        alphas.append(np.full(36, 0.95 * alpha_mult))

        return (
            np.concatenate(xs),
            np.concatenate(ys),
            np.concatenate(colors),
            np.concatenate(sizes),
            np.concatenate(alphas),
        )

    back = single_lily(-0.34, -0.04, 0.76, 0.72, 101)
    front = single_lily(0.28, 0.14, 0.96, 1.0, 202)
    return tuple(np.concatenate([b, f]) for b, f in zip(back, front))


def render_dramatic_frame(px, py, pcol, psz, palp, theme, progress, total_frames, frame_idx, rng, dpi=105):
    fig, ax = plt.subplots(figsize=(6.0, 6.3), dpi=dpi)
    bg = theme["bg"]
    fig.patch.set_facecolor(bg)
    ax.set_facecolor(bg)

    halo_scale = 0.25 + 0.75 * progress
    for center, max_r in [((-0.34, -0.04), 0.72), ((0.28, 0.14), 0.92)]:
        for radius_mult, a_val in [(1.0, 0.045), (0.58, 0.085), (0.26, 0.14)]:
            circle = plt.Circle(
                center,
                max_r * radius_mult * halo_scale,
                color=theme["halo"],
                alpha=a_val * progress,
                zorder=0,
            )
            ax.add_patch(circle)

    eased = 1 - ((1 - progress) ** 3)
    y_cutoff = -1.48 + 3.05 * min(1.0, eased * 1.08)
    mask = py <= y_cutoff

    jitter = max(0.0, (1.0 - eased) * 0.035)
    jx = px[mask] + rng.normal(0, jitter, size=np.sum(mask))
    jy = py[mask] + rng.normal(0, jitter, size=np.sum(mask))

    ax.scatter(
        jx,
        jy,
        c=pcol[mask],
        s=psz[mask] * (0.82 + 0.25 * eased),
        alpha=np.clip(palp[mask] * (0.65 + 0.35 * eased), 0.12, 1.0),
        edgecolors="none",
        zorder=2,
    )

    ax.text(
        0.04, 0.95, "TWIN BLOOM // LILIES",
        transform=ax.transAxes, color=theme["caption_color"], fontsize=8.5, fontweight="bold", va="top"
    )
    ax.text(
        0.96, 0.95, f"{frame_idx:02d}/{total_frames:02d}",
        transform=ax.transAxes, color="#C8C8D4", fontsize=8.5, va="top", ha="right"
    )
    ax.text(
        0.04, 0.04, f"STREAKS: {np.sum(mask):,}",
        transform=ax.transAxes, color="#8E8E9E", fontsize=8, va="bottom"
    )
    ax.text(
        0.96, 0.04, f"{int(progress * 100)}%",
        transform=ax.transAxes, color=theme["caption_color"], fontsize=8.5, fontweight="bold", va="bottom", ha="right"
    )

    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(-1.52, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")
    plt.tight_layout(pad=0.08)
    return fig


st.markdown(
    """
    <div style="text-align:center; padding: 0.4rem 0 0.7rem 0;">
        <h1 style="
            font-size: 2.25rem;
            font-weight: 900;
            letter-spacing: 0.3px;
            background: linear-gradient(90deg, #F6C90E, #FFB703, #7AE582, #FFD166);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 0.25rem;
        ">
            I love you CeeCee so much 🥺✨
        </h1>
        <p style="font-size:0.78rem; letter-spacing:2px; text-transform:uppercase; color:#A0A0B2; margin:0;">
            Just Because 💛 • Devotion ✨ • Grace 🥺 • Radiant Warmth 🌟
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

c1, c2, c3 = st.columns([1.2, 1, 1])
with c1:
    mood = st.selectbox("Dramatic mood 🎨", list(DRAMATIC_THEMES.keys()))
with c2:
    speed = st.select_slider("Pace ⚡", options=["Slow", "Smooth", "Fast"], value="Smooth")
with c3:
    st.markdown("<div style='height: 1.75rem;'></div>", unsafe_allow_html=True)
    replay = st.button("Replay 🔄", use_container_width=True)

st.markdown("<div style='height: 0.5rem;'></div>", unsafe_allow_html=True)

theme = DRAMATIC_THEMES[mood]
delays = {"Slow": 0.03, "Smooth": 0.01, "Fast": 0.002}
total_frames = 12

px, py, pcol, psz, palp = _cached_twin_lilies(mood)
status_slot = st.empty()
chart_slot = st.empty()

render_key = f"{mood}_{replay}"
if st.session_state.get("last_render_key") != render_key or replay:
    rng = np.random.default_rng(19)
    for i in range(1, total_frames + 1):
        prog = i / total_frames
        status_slot.caption(f"Blooming lilies... {int(prog * 100)}% ({i}/{total_frames})")
        fig = render_dramatic_frame(px, py, pcol, psz, palp, theme, prog, total_frames, i, rng, dpi=85)
        chart_slot.pyplot(fig, use_container_width=True)
        plt.close(fig)
        time.sleep(delays[speed])
    status_slot.empty()
    st.session_state["last_render_key"] = render_key
else:
    rng = np.random.default_rng(19)
    fig = render_dramatic_frame(px, py, pcol, psz, palp, theme, 1.0, total_frames, total_frames, rng, dpi=110)
    chart_slot.pyplot(fig, use_container_width=True)
    plt.close(fig)

caption_map = {
    "1 • Warm": "No special occasion needed—just wanted to remind you how much you mean to me 🥺💛",
    "2 • Twin Blooms": "Two blooms side by side—still just a fraction of how much I appreciate you ✨🥰",
    "3 • Bold": "Bold, warm, and unforgettable—just like the way you make my days feel 🌟😊",
}

st.markdown("<div style='height: 1.3rem;'></div>", unsafe_allow_html=True)

selected_slider_label = st.select_slider("Slide through captions 💬", options=list(caption_map.keys()))
chosen_caption = caption_map[selected_slider_label]

st.markdown("<div style='height: 1.1rem;'></div>", unsafe_allow_html=True)

st.markdown(
    f"""
    <div style="
        text-align:center;
        margin: 0.35rem auto 1.45rem auto;
        padding: 1.15rem 1.25rem;
        border-radius: 14px;
        background: rgba(255,255,255,0.035);
        border: 1px solid rgba(255,255,255,0.10);
    ">
        <p style="font-style:italic; color:{theme['caption_color']}; font-size:1.05rem; line-height:1.55; margin:0;">
            “{chosen_caption}”
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("<div style='height: 0.7rem;'></div>", unsafe_allow_html=True)

show_note = st.toggle("Open secret note for CeeCee 💌🥺")
if show_note:
    formatted_note = "<br>".join(line if line else "&nbsp;" for line in SECRET_NOTE.splitlines())
    st.markdown(
        f"""
        <div style="
            margin-top: 0.9rem;
            padding: 1.2rem 1.3rem;
            border-radius: 14px;
            background: rgba(255,255,255,0.04);
            border-left: 3px solid {theme['caption_color']};
            border-top: 1px solid rgba(255,255,255,0.08);
            border-right: 1px solid rgba(255,255,255,0.08);
            border-bottom: 1px solid rgba(255,255,255,0.08);
        ">
            <p style="color:#F3F3F8; font-size:0.98rem; line-height:1.65; margin:0;">
                {formatted_note}
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
