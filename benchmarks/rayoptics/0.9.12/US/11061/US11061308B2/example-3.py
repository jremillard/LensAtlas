"""Projection zoom lens, 9 elements, 5.18 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6
    1: (36.066,),
    2: (35.962,),
    3: (36.265,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, 1.9172e-05, -1.7116e-08, 1.224e-11, -3.946e-15, 1.3529e-19),
    2: (0.0, 3.9061e-06, 2.9215e-08, -5.7492e-11, 8.1749e-15, 1.6156e-17),
    13: (-3.4078, -3.2265e-05, 1.3933e-07, -3.1067e-10, 0.0, 0.0),
    14: (-1.7863, -2.7256e-05, -2.6737e-08, 1.1708e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d6):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-1870.676, 3.0, 1.53116),  # 1
        (35.715, 5.273, None),
        (35.434, 1.8, 1.8515),
        (17.506, 9.902, None),
        (268.58, 2.0, 1.8515),  # 5
        (19.203, d6, None),
        (32.593, 3.0, 1.76182),
        (-147.321, 9.855, None),
        (0.0, 6.0, None),
        (55.508, 5.5, 1.48749),  # 10
        (-12.367, 2.0, 1.8515),
        (37.029, 2.0, None),
        (25.729, 6.6, 1.497),
        (-16.342, 0.1, None),
        (52.528, 1.0, 1.85896),  # 15
        (22.684, 8.0, 1.497),
        (-21.453, 3.0, None),
        (0.0, 23.0, 1.51633),
        (0.0, 2.998, None),  # 19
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
