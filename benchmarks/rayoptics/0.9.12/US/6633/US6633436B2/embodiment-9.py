"""Zoom projection lens, 12 elements, 33.17 to 43.13 mm, f/1.7 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12, d15, d17, d22, d26
    1: (12.03, 4.4, 4.96, 11.67, 0.89, 0.61342),
    2: (5.7, 2.8, 6.56, 12.05, 6.85, 0.608857),
    3: (0.93, 0.97, 8.45, 11.88, 11.73, 0.611613),
}


def rows(d8, d12, d15, d17, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (135.349, 5.31, 1.62299),  # 1
        (-261.785, 0.19, None),
        (77.542, 2.2, 1.60311),
        (27.887, 10.8, None),
        (-52.176, 1.7, 1.51633),  # 5
        (68.068, 6.19, None),
        (118.172, 2.49, 1.834),
        (-3983.315, d8, None),
        (92.714, 3.9, 1.834),
        (-70.519, 1.01, None),  # 10
        (-43.867, 1.3, 1.74077),
        (-338.058, d12, None),
        (45.47, 4.97, 1.713),
        (-96.933, 4.53, None),
        (0.0, d15, None),  # 15
        (54.871, 1.1, 1.51823),
        (23.723, d17, None),
        (-18.008, 1.5, 1.76182),
        (124.892, 8.4, 1.51633),
        (-24.775, 0.19, None),  # 20
        (-162.271, 5.63, 1.6968),
        (-37.421, d22, None),
        (62.739, 6.63, 1.7859),
        (-217.192, 15.0, None),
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
