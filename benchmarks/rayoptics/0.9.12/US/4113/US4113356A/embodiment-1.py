"""Zoom lens, 19 elements, 16 to 192 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d8, d16, d19, d34
    1: (1.63, 71.05, 1.37, 25.4069),
    2: (45.3, 16.32, 12.43, 25.38564),
    3: (66.72, 5.96, 1.37, 25.38596),
}


def rows(d8, d16, d19, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (158.296, 11.5, 1.623),  # 1
        (2197.098, 0.2, None),
        (213.115, 3.0, 1.805),
        (85.546, 3.5, None),
        (89.756, 17.0, 1.623),  # 5
        (758.509, 0.2, None),
        (99.704, 9.0, 1.623),
        (316.846, d8, None),
        (429.751, 6.0, 1.805),
        (-78.647, 1.8, 1.697),  # 10
        (37.297, 4.8, None),
        (-223.383, 3.8, 1.805),
        (-62.115, 1.2, 1.697),
        (65.013, 4.6, None),
        (-36.284, 1.6, 1.62),  # 15
        (-469.412, d16, None),
        (-41.846, 0.8, 1.56),
        (40.239, 2.4, 1.548),
        (-753.479, d19, None),
        (196.376, 2.8, 1.516),  # 20
        (-64.862, 0.2, None),
        (77.367, 2.5, 1.516),
        (-171.623, 0.6, None),
        (1114.209, 2.5, 1.516),
        (-118.819, 0.2, None),  # 25
        (29.349, 18.0, 1.515),
        (-28.1, 1.8, 1.755),
        (1438.933, 10.8, None),
        (72.293, 1.8, 1.755),
        (18.709, 9.5, None),  # 30
        (63.955, 3.0, 1.541),
        (-200.489, 0.2, None),
        (32.745, 4.0, 1.541),
        (-59.973, d34, None),  # 34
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
