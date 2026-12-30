"""Zoom lens, 9 elements, 100 to 186.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (60.76, 9.02, 106.497032),
    2: (26.61, 34.38, 106.306953),
    3: (3.28, 67.12, 105.629164),
}


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (94.354, 4.42, 1.6968),  # 1
        (44.247, 19.35, None),
        (-387.983, 3.59, 1.6968),
        (410.861, 0.28, None),
        (63.918, 7.24, 1.7552),  # 5
        (97.865, d6, None),
        (85.164, 8.83, 1.6516),
        (-305.402, 6.61, None),
        (53.253, 10.75, 1.62041),
        (-129.178, 2.53, 1.76182),  # 10
        (553.391, 5.6, None),
        (-189.913, 2.35, 1.783),
        (49.284, 4.54, None),
        (-358.404, 5.52, 1.72825),
        (-66.234, d15, None),  # 15
        (-99.29, 4.58, 1.50137),
        (-96.695, d17, None),  # 17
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
