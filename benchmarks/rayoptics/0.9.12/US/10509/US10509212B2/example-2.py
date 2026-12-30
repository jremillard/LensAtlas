"""Projection lens with an image inside, 14 elements, 3.6 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.94077123, 0.0031764698, -9.3811949e-05, -4.8655612e-06, 3.3962205e-07, 1.6300228e-10, -4.4203958e-10, 5.6477053e-12, 3.2291467e-13, -6.7017425e-15, -1.3722357e-16, 3.8282854e-18, 3.1929131e-20, -1.2083622e-21, -2.9387204e-24, 2.0195645e-25, -1.9203799e-28, -1.3970253e-29, 4.2833716e-32),
    2: (-0.993083263, 0.0027615604, -0.00014936463, 4.8167827e-05, -6.2004895e-06, 3.7671793e-07, -1.0923612e-08, 1.0126872e-10, 2.1726518e-12, -2.7328367e-13, 1.7391016e-14, -2.2228934e-16, -1.709584e-17, 5.7994196e-19, -2.2350932e-21, 8.0274762e-24, -6.9337704e-24, 1.8258601e-25, -1.3991719e-27),
    15: (0.2132893, -0.00020438065, 0.00016513885, -1.2284473e-05, 1.8666289e-07, 2.7667061e-08, -1.1498411e-09, -4.5807173e-11, 2.4625422e-12, 4.8364254e-14, -2.8288733e-15, -3.1717436e-17, 1.9199068e-18, 1.2580213e-20, -7.6931005e-22, -2.7622761e-24, 1.6821341e-25, 2.5730754e-28, -1.5468652e-29),
    16: (-0.30492494, -0.00035222927, 0.00017010431, -8.7916919e-06, -2.7480452e-07, 5.1857719e-08, -8.4509156e-10, -1.3349034e-10, 4.3708682e-12, 1.8046184e-13, -7.87423e-15, -1.3676194e-16, 7.5360612e-18, 5.8120607e-20, -4.0715705e-21, -1.2767124e-23, 1.1733705e-24, 1.0981766e-27, -1.404715e-28),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-8.1505, 4.7817, 1.53158),  # 1
    (-13.9188, 4.138, None),
    (72.1695, 2.0971, 1.7725),
    (15.9346, 19.5487, None),
    (-30.838, 5.8715, 1.6516),  # 5
    (39.9915, 5.0658, None),
    (60.3438, 8.9883, 1.83481),
    (-49.5325, 27.4817, None),
    (44.4406, 4.536, 1.59282),
    (399.0062, 30.6915, None),  # 10
    (66.9803, 17.0323, 1.59282),
    (-23.6227, 1.2993, 1.68893),
    (29.3078, 19.3647, 1.53775),
    (-60.736, 4.773, None),
    (-27.1126, 4.5086, 1.51007),  # 15
    (-22.35, 35.073, None),
    (109.904, 10.2106, 1.84666),
    (5752.5002, 199.9987, None),
    (-1630.0189, 8.5, 1.83481),
    (-134.4849, 125.5516, None),  # 20
    (57.4098, 1.0008, 1.84666),
    (27.9999, 8.8357, 1.59282),
    (-252.3368, 49.8739, None),
    (97.8544, 4.501, 1.92286),
    (-91.1934, 9.1, None),  # 25
    (0.0, 25.0, 1.51633),
    (0.0, 0.3871391, None),  # 27
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
