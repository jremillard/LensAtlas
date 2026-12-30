"""Zoom lens, 6 elements, 5.65 to 16.05 mm, f/4.04 to 6.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 7
EPD = 0.28  # no value depends on it

POSITIONS = {  # d2, d7, d11, d13, d15
    1: (10.2765, 1.0, 2.3615, 0.5, 0.9998599),
    2: (4.3006, 1.2945, 7.0096, 1.2562, 1.276938),
    3: (1.35, 1.9619, 7.8695, 2.2356, 1.720812),
}


def rows(d2, d7, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (31.2774, 0.8, 1.8042),  # 1
        (5.2675, d2, None),
        (13.6074, 1.1, 1.8045),
        (-15.1669, 0.1, None),
        (3.4066, 1.3, 1.5168),  # 5
        (-149.6958, 0.3, None),
        (0.0, d7, None),
        (-6.654, 0.8, 1.84666),
        (2.877, 1.8, None),
        (-54.0995, 1.498, 1.51823),  # 10
        (-4.046, d11, None),
        (-158.8832, 2.114, 1.62041),
        (-7.8881, d13, None),
        (0.0, 3.05, 1.5168),
        (0.0, d15, None),  # 15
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
