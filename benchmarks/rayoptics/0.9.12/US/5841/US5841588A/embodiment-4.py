"""Zoom lens, 15 elements, 71.4 to 292 mm, f/4.31 to 5.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d13, d22, d26
    1: (2.17556, 3.39403, 51.0899, 24.98578, 42.27512),
    2: (29.01922, 13.26123, 20.17832, 19.1865, 65.86963),
    3: (66.69506, 8.12835, 4.63923, 2.18263, 93.39435),
}


def rows(d5, d9, d13, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (217.6503, 2.2, 1.80384),  # 1
        (89.1633, 6.8, 1.49782),
        (-498.8014, 0.4, None),
        (89.467, 5.8, 1.5168),
        (-3736.0158, d5, None),  # 5
        (-158.2214, 1.7, 1.796681),
        (45.6099, 2.0, None),
        (35.4537, 4.6, 1.648311),
        (238.8331, d9, None),
        (-65.2722, 1.5, 1.79631),  # 10
        (47.0116, 1.6, None),
        (58.7953, 4.3, 1.69911),
        (-115.2664, d13, None),
        (9317.0204, 2.0, 1.79631),
        (85.9814, 3.6, 1.51823),  # 15
        (-86.4694, 0.8, None),
        (80.0, 6.0, 1.64),
        (-35.35, 1.5, 1.80384),
        (-106.9423, 0.8, None),
        (77.4474, 4.1, 1.48749),  # 20
        (-56.916, 2.0, 1.60342),
        (-144.4759, d22, None),
        (191.648, 3.0, 1.69911),
        (-73.6202, 3.8, None),
        (-65.3122, 1.5, 1.772789),  # 25
        (33.4495, d26, None),  # 26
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
