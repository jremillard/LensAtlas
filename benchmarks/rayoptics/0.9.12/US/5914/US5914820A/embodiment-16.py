"""Zoom lens, 12 elements, 82.5 to 55 mm, f/3.02 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d25
    1: (3.0, 27.634, 8.738604),
    2: (18.869, 11.64, 8.738696),
    3: (32.472, 2.5, 8.738691),
}


def rows(d6, d12, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (154.353, 4.0, 1.618),  # 1
        (40.773, 10.392, None),
        (42.203, 7.0, 1.70055),
        (58.991, 7.517, None),
        (839.835, 3.0, 1.618),  # 5
        (141.92, d6, None),
        (68.935, 5.0, 1.618),
        (-1402.564, 0.5, None),
        (82.107, 3.0, 1.80518),
        (40.768, 2.0, None),  # 10
        (50.572, 7.0, 1.618),
        (-172.006, d12, None),
        (31.907, 8.0, 1.84666),
        (30.613, 14.0, None),
        (-94.551, 4.0, 1.6815),  # 15
        (47.744, 10.0, None),
        (1274.275, 4.0, 1.80518),
        (107.683, 12.0, 1.6968),
        (-75.076, 0.5, None),
        (82.235, 12.0, 1.618),  # 20
        (-175.539, 1.0, None),
        (624.333, 7.0, 1.618),
        (-285.428, 5.0, None),
        (0.0, 40.0, 1.5168),
        (0.0, d25, None),  # 25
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
