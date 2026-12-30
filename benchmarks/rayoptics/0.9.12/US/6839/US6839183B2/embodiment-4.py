"""Wide zoom lens for a digital camera, 5.46-10.3 mm, f/2.80, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (10.54, 1.97, 3.488, 0.9995043),
    2: (6.07, 5.32, 2.941, 1.000493),
    3: (2.61, 9.08, 2.662, 0.9995832),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (0.0, -0.00125158, -7.36058e-05, 4.71145e-06, -3.52523e-07, -2.48578e-08, 1.63867e-09, 8.60799e-11, -6.99256e-12),
    6: (0.0, -0.000271931, -4.28856e-06, 1.39331e-07, -1.82447e-08, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.000527088, 5.38798e-05, -4.49466e-06, 3.84591e-07, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -0.000237561, 1.80259e-05, -1.22704e-06, 4.26973e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (131.264, 1.19, 1.8061),  # 1
        (4.339, 1.79, None),
        (10.025, 1.71, 1.84666),
        (83.514, d4, None),
        (0.0, 1.0, None),  # 5
        (5.254, 2.89, 1.72342),
        (-12.832, 0.21, None),
        (-10.581, 0.8, 1.80518),
        (4.956, 0.39, None),
        (7.243, 2.6, 1.5168),  # 10
        (-10.538, d11, None),
        (8.736, 1.65, 1.48749),
        (20.34, d13, None),
        (0.0, 3.25, 1.5168),
        (0.0, d15, None),  # 15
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
