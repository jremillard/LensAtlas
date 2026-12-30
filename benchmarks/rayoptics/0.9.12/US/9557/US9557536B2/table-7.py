"""Zoom lens, 9 elements, 4.00 to 11.40 mm, f/2.88 to 5.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.2  # no value depends on it

POSITIONS = {  # d7, d12, d14
    1: (6.922, 2.448, 1.46),
    2: (3.575, 2.674, 4.581),
    3: (0.25, 4.378, 6.202),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    9: (0.0, 0.0, -0.00082229, 0.0, 0.0001321, 0.0, -6.9276e-05, 0.0, 1.6105e-05, 0.0, -1.3852e-06, 0.0, 0.0),
    12: (0.0, 0.0, 0.0018236, 0.0, -0.00012125, 0.0, 4.7657e-05, 0.0, -1.2781e-05, 0.0, 1.5336e-06, 0.0, 0.0),
    13: (0.0, -0.012209, 0.051245, -0.077423, 0.049824, 0.0, -0.012798, 0.0, 0.0032326, 0.0, -0.00046735, 0.0, 2.7327e-05),
    14: (0.0, -0.013583, 0.050722, -0.069709, 0.041709, 0.0, -0.0094091, 0.0, 0.0020649, 0.0, -0.0002394, 0.0, 8.7788e-06),
    15: (0.0, 0.0, 0.0018367, 0.0, 3.5552e-05, 0.0, -1.3027e-05, 0.0, 1.2547e-06, 0.0, -3.6204e-08, 0.0, 0.0),
    16: (0.0, 0.0, 0.0037182, 0.0, 0.00014023, 0.0, -4.815e-05, 0.0, 4.0143e-06, 0.0, -1.1101e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3, 1.91082),  # 1
        (8.527, 0.696, None),
        (0.0, 5.049, 2.00069),
        (0.0, 0.445, None),
        (-5.937, 0.3, 1.618),  # 5
        (-91.293, 0.83, 1.94594),
        (-13.577, d7, None),
        (0.0, 0.0, None),
        (5.905, 2.025, 1.8208),
        (-6.899, 0.7, 1.69895),  # 10
        (3.959, 1.784, 1.59201),
        (-8.647, d12, None),
        (-21.083, 0.3, 1.5447),
        (5.16, d14, None),
        (14.548, 2.3, 1.5447),  # 15
        (-7.938, 1.608, None),
        (0.0, 0.21, 1.5168),
        (0.0, 0.64, None),  # 18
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
