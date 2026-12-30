"""Zoom lens for a projector, 12 elements, 36.52 to 43.81 mm, f/2 to 2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12, d15, d17, d22, d26
    1: (8.59, 2.03, 2.85, 12.17, 0.59, 0.7485),
    2: (4.08, 1.51, 3.8, 12.41, 4.42, 0.7557),
    3: (0.67, 0.99, 4.74, 12.25, 7.56, 0.7585),
}


def rows(d8, d12, d15, d17, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (309.395, 3.35, 1.65844),  # 1
        (-188.927, 0.19, None),
        (51.996, 2.2, 1.60311),
        (24.057, 8.8, None),
        (-46.4, 1.7, 1.51633),  # 5
        (206.471, 3.03, None),
        (82.675, 1.8, 1.834),
        (170.474, d8, None),
        (71.248, 3.51, 1.79952),
        (-71.248, 0.91, None),  # 10
        (-38.872, 1.3, 1.69895),
        (-138.142, d12, None),
        (37.928, 4.18, 1.6968),
        (-92.148, 3.95, None),
        (0.0, d15, None),  # 15
        (76.399, 1.1, 1.51633),
        (20.701, d17, None),
        (-15.886, 1.55, 1.76182),
        (169.542, 8.27, 1.51633),
        (-21.741, 0.19, None),  # 20
        (-241.004, 5.43, 1.6968),
        (-39.919, d22, None),
        (77.964, 6.17, 1.7859),
        (-117.685, 15.0, None),
        (0.0, 32.0, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
