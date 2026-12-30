"""Zoom lens, 16 elements, 52.495 to 202.528 mm, f/2.85 to 3.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d17, d23, d32
    1: (12.271, 1.08, 31.006, 1.0, 31.646),
    2: (54.838, 5.365, 18.87, 9.958, 35.294),
    3: (90.856, 1.494, 1.0, 1.0, 51.02),
}


def rows(d6, d10, d17, d23, d32):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (134.352, 3.88, 1.84666),  # 1
        (102.269, 0.5, None),
        (98.299, 7.32, 1.497),
        (-2404.845, 0.1, None),
        (152.702, 5.55, 1.497),  # 5
        (284.317, d6, None),
        (53.171, 2.88, 1.84666),
        (39.727, 0.78, None),
        (41.809, 7.82, 1.51633),
        (-2325.181, d10, None),  # 10
        (-1241.062, 2.22, 1.883),
        (34.009, 3.355, None),
        (-85.209, 2.0, 1.48749),
        (31.029, 5.55, 1.84666),
        (-300.286, 1.937, None),  # 15
        (-39.205, 2.0, 1.7432),
        (-7498.725, d17, None),
        (1994.631, 4.12, 1.6968),
        (-79.281, 0.117, None),
        (73665.518, 2.66, 1.8061),  # 20
        (62.335, 0.4, None),
        (58.368, 6.5, 1.497),
        (-51.128, d23, None),
        (0.0, 1.29, None),
        (30.757, 6.32, 1.497),  # 25
        (-554.797, 1.355, None),
        (-66.122, 2.68, 1.64769),
        (175.835, 22.961, None),
        (188.147, 5.01, 1.6516),
        (-45.511, 11.344, None),  # 30
        (-25.293, 1.88, 1.83481),
        (-47.49, d32, None),
        (0.0, 4.0, 1.51633),
        (0.0, 1.0, None),  # 34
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
