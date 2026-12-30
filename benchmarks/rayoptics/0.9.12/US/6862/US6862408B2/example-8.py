"""Zoom lens, 4 elements, 4.602 to 13.499 mm, f/3.18 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d9
    1: (18.24, 6.93),
    2: (7.64, 9.42),
    3: (1.8, 13.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.0, 0.0009943, -1.78716e-05, 1.02248e-07, 9.42736e-14),
    2: (-0.354, -1.03647e-09, 4.10242e-05, -1.41162e-06, 8.3075e-14),
    3: (-1.944, 2.28074e-05, 2.40815e-11, 3.19088e-10, -1.9926e-12),
    4: (-0.002, -0.000504587, -8.52842e-06, -6.20027e-12, -8.50488e-13),
    6: (-0.816, 2.77495e-08, 1.01467e-07, -1.01668e-05, 5.38886e-08),
    7: (0.001, 0.00230715, -0.000718727, 6.6289e-05, -2.13592e-06),
    8: (-9001285239.73, 0.00843472, -0.000810855, 5.82965e-05, -8.91948e-07),
    9: (-0.031, 0.0102466, -2.25829e-08, 3.60456e-09, 5.29958e-06),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-728766774.65, 1.2, 1.79952),  # 1
        (5.056, 1.98, None),
        (5.667, 1.7, 1.82114),
        (9.397, d4, None),
        (0.0, 0.8, None),  # 5
        (3.929, 2.93, 1.497),
        (-9.956, 0.1, None),
        (405054.351, 0.8, 1.82114),
        (9.89, d9, None),
        (0.0, 0.96, 1.54771),  # 10
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.99, None),  # 13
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
