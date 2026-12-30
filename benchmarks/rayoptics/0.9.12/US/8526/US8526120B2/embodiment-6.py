"""Zoom lens, 25 elements, 8.7 to 661.2 mm, f/1.85 to 3.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 28
EPD = 0.44  # no value depends on it

POSITIONS = {  # d10, d18, d27
    1: (3.28, 244.9, 2.5),
    2: (73.28, 166.97, 10.42),
    3: (128.04, 95.58, 27.06),
    4: (153.28, 45.84, 51.56),
    5: (163.92, 4.48, 82.27),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    21: (0.930831, -8.10486e-08, 2.59343e-10, -6.02207e-13, 5.84188e-16, -1.94896e-19),
}  # fmt: skip


def rows(d10, d18, d27):
    """Surfaces 1 to 47: radius (0 is flat), thickness, index."""
    return [
        (563.041, 4.0, 1.834),  # 1
        (214.634, 0.43, None),
        (210.123, 26.91, 1.43387),
        (4352.387, 21.78, None),
        (412.773, 15.85, 1.43387),  # 5
        (-2501.429, 0.5, None),
        (319.038, 22.93, 1.43875),
        (-782.09, 0.77, None),
        (135.854, 16.34, 1.497),
        (232.566, d10, None),  # 10
        (1256.346, 2.0, 1.90366),
        (35.337, 10.64, None),
        (-60.69, 1.5, 1.883),
        (47.323, 6.51, 1.80809),
        (486.018, 0.1, None),  # 15
        (85.691, 7.5, 1.80809),
        (-67.397, 1.5, 1.883),
        (412.528, d18, None),
        (324.833, 7.72, 1.5924),
        (-125.693, 0.2, None),  # 20
        (163.515, 7.33, 1.497),
        (-628.204, 0.2, None),
        (80.348, 2.5, 1.80515),
        (46.198, 12.76, 1.497),
        (6677.954, 1.0, None),  # 25
        (257.775, 4.79, 1.618),
        (-1002.846, d27, None),
        (0.0, 3.08, None),
        (-68.398, 1.8, 1.816),
        (40.558, 5.93, 1.80809),  # 30
        (0.0, 9.47, None),
        (-232.917, 3.6, 1.816),
        (82.935, 14.61, 1.78472),
        (97.27, 15.0, None),
        (171.862, 9.06, 1.48749),  # 35
        (-50.479, 0.53, None),
        (-307.032, 2.5, 1.83403),
        (60.597, 8.93, 1.497),
        (-71.414, 0.2, None),
        (293.937, 7.92, 1.497),  # 40
        (-50.753, 2.5, 1.883),
        (-79.184, 1.23, None),
        (80.9, 7.61, 1.48749),
        (-325.733, 5.0, None),
        (0.0, 33.0, 1.60859),  # 45
        (0.0, 13.2, 1.51633),
        (0.0, 15.0, None),  # 47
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
