"""Zoom lens, 15 elements, 11.7 to 70 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.59  # no value depends on it

POSITIONS = {  # d5, d10, d12, d28
    1: (1.198, 26.102, 5.054, 17.88945),
    2: (16.675, 7.744, 7.934, 17.88949),
    3: (26.328, 4.783, 1.243, 17.88915),
}


def rows(d5, d10, d12, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (91.324, 2.0, 1.80518),  # 1
        (41.801, 9.45, 1.58913),
        (-276.68, 0.2, None),
        (36.514, 7.23, 1.62041),
        (152.339, d5, None),  # 5
        (104.245, 0.9, 1.6968),
        (14.363, 4.46, None),
        (-24.914, 0.8, 1.713),
        (20.873, 3.0, 1.84666),
        (264.523, d10, None),  # 10
        (-18.08, 0.92, 1.5168),
        (-68.102, d12, None),
        (-71.861, 2.65, 1.6968),
        (-26.171, 0.25, None),
        (83.417, 2.8, 1.5168),  # 15
        (-61.319, 3.8, None),
        (20.681, 4.35, 1.5168),
        (-2379.805, 0.35, None),
        (48.33, 2.2, 1.5168),
        (85.543, 1.6, None),  # 20
        (-52.293, 1.1, 1.84666),
        (514.809, 10.13, None),
        (-16939.679, 1.1, 1.80518),
        (20.318, 2.9, None),
        (45.662, 2.85, 1.713),  # 25
        (-27.442, 0.12, None),
        (17.532, 2.3, 1.6968),
        (33.218, d28, None),  # 28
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
