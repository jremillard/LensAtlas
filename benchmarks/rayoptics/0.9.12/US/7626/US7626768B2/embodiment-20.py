"""Zoom lens, 7 elements, 6.24 to 17.77 mm, f/1.96 to 3.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.31  # no value depends on it

POSITIONS = {  # d6, d12, d14, d18
    1: (10.82, 6.48, 0.76, 0.470754),
    2: (4.83, 7.63, 3.33, 0.475173),
    3: (1.15, 10.44, 6.5, 0.465785),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000604773, -3.93535e-05, 1.50574e-06, -2.68733e-08, 1.91711e-10),
    2: (0.0, 0.000282447, -3.82997e-05, -1.81821e-07, 6.33095e-08, -1.66775e-09),
    7: (0.0, -0.000484216, -3.64447e-06, 1.18953e-07, -7.5055e-10, 0.0),
    8: (0.0, 0.000548392, -7.15368e-06, 4.10325e-07, -4.5899e-09, 0.0),
    13: (0.0, -0.00360325, -0.00015052, 1.46674e-05, -1.54888e-07, -4.61722e-08),
    14: (0.0, -0.00361113, -5.28512e-05, 9.98329e-06, -4.42543e-07, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (15.937, 0.72, 1.8208),  # 1
        (5.803, 3.4, None),
        (11.046, 1.6, 1.84666),
        (50.714, 1.19, None),
        (-10.906, 0.6, 1.72916),  # 5
        (217.04, d6, None),
        (6.498, 2.29, 1.694),
        (-19.146, 0.1, None),
        (9.474, 0.7, 1.94595),
        (5.53, 2.59, None),  # 10
        (-17.031, 1.15, 1.48749),
        (-7.278, d12, None),
        (-33.208, 1.2, 1.5247),
        (96.11, d14, None),
        (0.0, 0.64, 1.54892),  # 15
        (0.0, 0.64, None),
        (0.0, 0.64, 1.5168),
        (0.0, d18, None),  # 18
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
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
