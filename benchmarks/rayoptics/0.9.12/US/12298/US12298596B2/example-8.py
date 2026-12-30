"""Projection lens, 6 elements, 16.553 mm, f/1.500. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.83  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, 3.50352e-05, -5.34007e-07, 3.52977e-09, -3.7269e-12, -8.11815e-14, 4.08512e-16, -5.89907e-19),
    3: (-0.584539, 4.59374e-05, -6.38672e-07, -4.46868e-09, 2.07339e-10, -2.22201e-12, 9.78366e-15, -1.48197e-17),
    13: (0.0, 2.56089e-06, 9.16536e-08, -2.05806e-09, 1.16464e-11, -1.20755e-13, 5.15549e-16, -1.19209e-18),
    14: (0.0, 1.93006e-05, 1.79293e-07, -3.39174e-09, 1.67273e-11, -1.02251e-13, 2.4249e-16, -1.70617e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (78.04, 2.0, 1.5251),
    (11.73, 20.31931, None),
    (0.0, 15.937, None),
    (33.96, 5.529, 1.8503),  # 5
    (-140.31, 6.89032, None),
    (0.0, 3.528, None),
    (41.35, 7.729, 1.4875),
    (-18.55, 0.8, 1.8467),
    (29.1, 8.199, None),  # 10
    (39.79, 7.359, 1.5163),
    (-25.28, 0.1, None),
    (27.05, 3.0, 1.5251),
    (67.54, 5.0, None),
    (0.0, 0.00019, None),  # 15
    (0.0, 26.0, 1.5168),
    (0.0, 4.83918, None),
    (0.0, -0.009, None),  # 18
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
