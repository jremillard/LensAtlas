"""Zoom lens, 11 elements, 5.47 to 15.6 mm, f/1.2 to 2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.27  # no value depends on it

POSITIONS = {  # d3, d9, d18, d20, d24
    1: (0.821, 13.169, 4.356, 2.008, 0.61326),
    2: (4.981, 4.501, 6.663, 2.956, 0.62362),
    3: (13.692, 0.774, 10.274, 2.515, 0.65142),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.0, -4.21449e-05, 1.31079e-06, -1.4361e-08, 5.3917e-11),
    5: (-0.078611, -0.000131693, 5.43423e-07, 5.31644e-09, 0.0),
    8: (0.553358, -7.23172e-05, -5.48425e-07, 0.0, 0.0),
    9: (6.963384, -1.63105e-05, -6.11432e-07, -3.89687e-09, 0.0),
    10: (-0.161661, -7.52129e-05, 8.99974e-07, -6.46305e-09, 0.0),
    11: (-11.384676, 0.000103903, 7.40714e-07, -1.77027e-08, 4.42512e-11),
    16: (1.629933, -0.000260367, -7.94256e-06, -7.19785e-08, 0.0),
    19: (-1.906898, 0.000404856, -2.90833e-06, 0.0, 0.0),
    20: (-1.0, 0.000252105, -8.54981e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d18, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (48.778, 0.7, 2.00272),  # 1
        (27.627, 3.804, 1.91082),
        (0.0, d3, None),
        (279.832, 0.7, 1.85135),
        (8.0, 4.419, None),  # 5
        (-17.865, 0.5, 1.48749),
        (33.893, 0.5, None),
        (16.77, 1.881, 2.00178),
        (52.572, d9, None),
        (10.087, 3.021, 1.80182),  # 10
        (-50.831, 0.1, None),
        (10.914, 2.3, 1.8042),
        (-50.0, 0.35, 1.76182),
        (5.955, 1.5, None),
        (0.0, 0.954, None),  # 15
        (-14.952, 0.5, 1.68893),
        (7.518, 2.945, 1.7725),
        (-10.704, d18, None),
        (11.0, 1.842, 1.76802),
        (21.693, d20, None),  # 20
        (0.0, 0.3, 1.5168),
        (0.0, 0.3, None),
        (0.0, 0.5, 1.5168),
        (0.0, d24, None),  # 24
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
