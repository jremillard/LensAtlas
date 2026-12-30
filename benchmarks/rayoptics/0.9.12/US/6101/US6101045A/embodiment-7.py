"""Zoom lens, 15 elements, 102.49 to 390 mm, f/4.6 to 6.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14, d22, d27
    1: (2.0, 50.186, 31.312, 35.984766),
    2: (38.139, 26.566, 18.794, 68.11745),
    3: (78.698, 3.801, 0.999, 107.477364),
}


def rows(d10, d14, d22, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (305.15, 2.5, 1.7495),  # 1
        (113.747, 0.1, None),
        (113.747, 8.0, 1.4952),
        (-201.331, 0.2, None),
        (97.28, 7.0, 1.48749),  # 5
        (-241.963, 2.0, 1.66446),
        (-912.542, 3.0, None),
        (-175.089, 5.0, 1.7569),
        (-105.0, 1.926, 1.705),
        (-210.949, d10, None),  # 10
        (-84.155, 1.4, 1.6968),
        (66.744, 4.35, None),
        (89.458, 2.4, 1.7552),
        (-405.569, d14, None),
        (-102.412, 1.5, 1.84666),  # 15
        (52.264, 2.7, None),
        (396.646, 3.0, 1.5927),
        (-58.865, 1.4, None),
        (93.421, 2.4, 1.54072),
        (-121.347, 0.1, None),  # 20
        (49.68, 4.5, 1.48749),
        (-56.036, d22, None),
        (166.429, 1.2, 1.7545),
        (31.241, 3.3, None),
        (-222.323, 3.2, 1.67339),  # 25
        (-28.701, 1.2, 1.6968),
        (929.092, d27, None),  # 27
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
