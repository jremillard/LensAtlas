"""Zoom lens, 12 elements, 72.2 to 193.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (1.46, 59.14, 38.84521),
    2: (21.38, 29.25, 38.64269),
    3: (28.26, 1.45, 38.44813),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (117.6, 3.0, 1.785),  # 1
        (60.14, 8.1, 1.517),
        (-343.26, 0.1, None),
        (75.57, 6.0, 1.517),
        (-960.0, d5, None),  # 5
        (-773.48, 2.0, 1.72),
        (55.15, 3.85, None),
        (-78.38, 2.0, 1.743),
        (32.58, 5.05, 1.805),
        (219.88, d10, None),  # 10
        (45.8, 5.1, 1.667),
        (-160.0, 0.2, None),
        (36.25, 5.4, 1.517),
        (-188.96, 1.5, 1.805),
        (101.76, 3.22, None),  # 15
        (-169.64, 2.0, 1.805),
        (270.68, 42.53, None),
        (-18.37, 2.0, 1.743),
        (-38.3, 0.2, None),
        (117.6, 3.9, 1.626),  # 20
        (-76.42, d21, None),  # 21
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
