"""Zoom lens, 25 elements, 26 to 250 mm, f/3.12 to 3.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 29
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d20, d23, d28
    1: (1.28, 48.44, 0.83, 4.6),
    2: (19.85, 16.88, 9.94, 8.48),
    3: (31.46, 4.34, 13.37, 5.98),
    4: (44.68, 2.24, 6.56, 1.67),
    5: (47.7, 2.22, 1.01, 4.22),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.38227, 1.4019e-07, -1.13514e-11, 6.54402e-15, -3.13083e-18, 4.10027e-22),
    20: (97.3806, -7.65768e-06, 1.94257e-10, -1.69439e-11, 2.00669e-13, 4.14074e-17),
    24: (-3.64431, -1.81921e-06, 1.13583e-09, 9.03131e-13, -7.37879e-15, 1.02297e-17),
}  # fmt: skip


def rows(d13, d20, d23, d28):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (-255.86413, 2.7, 1.749505),  # 1
        (124.1745, 1.26279, None),
        (130.00399, 5.33282, 1.95906),
        (233.48777, 1.6282, None),
        (154.36409, 11.97476, 1.603112),  # 5
        (-231.21832, 9.64989, None),
        (172.78328, 2.4, 1.85478),
        (68.45633, 10.53411, 1.43875),
        (706.17494, 5.91133, None),
        (94.33991, 9.64128, 1.43387),  # 10
        (-659.90884, 0.2, None),
        (81.76972, 8.31624, 1.76385),
        (675.9207, d13, None),
        (421.09085, 0.9, 1.76385),
        (17.17801, 6.33773, None),  # 15
        (-43.66234, 0.75, 1.76385),
        (39.17645, 6.47622, 1.85478),
        (-25.17447, 1.16499, None),
        (-20.98153, 1.0, 1.800999),
        (-149.55113, d20, None),  # 20
        (-49.6098, 1.3, 1.8919),
        (122.30096, 3.83215, 1.89286),
        (-157.65496, d23, None),
        (87.52996, 6.41298, 1.712995),
        (-57.43189, 0.19184, None),  # 25
        (47.43691, 1.1, 1.85478),
        (33.74148, 6.22171, 1.43875),
        (243.0556, d28, None),
        (0.0, 1.92449, None),
        (188.98008, 7.38626, 1.48749),  # 30
        (-33.89468, 1.8, 2.001),
        (124.97658, 6.10135, None),
        (121.55348, 6.54314, 1.673),
        (-45.9076, 40.35933, None),
        (61.41162, 5.37641, 1.808095),  # 35
        (-314.96876, 9.41686, None),
        (97.49028, 6.23976, 1.567322),
        (-48.72723, 1.1, 1.95375),
        (43.25967, 3.22467, None),
        (69.47495, 9.81876, 1.43875),  # 40
        (-20.47123, 1.1, 1.882997),
        (-183.89126, 0.28892, None),
        (87.99168, 9.1456, 1.43875),
        (-31.02338, 38.79, None),  # 44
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
