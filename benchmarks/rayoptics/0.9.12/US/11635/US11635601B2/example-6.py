"""US11635601B2/example-6: zoom lens, 17 elements, 46.36 to 97.11 mm, f/4.1 to 4.11. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d3, d13, d28
    1: (46.36, 4.1, 1.28, 18.47, 4.0),
    2: (64.4, 4.1, 10.02, 10.98, 15.16),
    3: (97.11, 4.11, 26.56, 3.99, 27.25),
}

ASPHERES = {  # surface: K, A4, A5, ... A20
    6: (0.0, 9.8575934e-06, -1.6351864e-07, 1.6545222e-10, -1.3456418e-10, -1.2244709e-11, -5.6822535e-13, -1.7713868e-14, -2.6941992e-16, 1.1285879e-17, 1.0928073e-18, 3.2128498e-20, -2.2910758e-21, -4.2217269e-22, -3.6025079e-23, -1.7205607e-24, 3.887625e-26, 1.8208998e-26),
    7: (0.0, 5.4708584e-06, 1.0519323e-07, -1.4142729e-08, -5.1742615e-10, -8.6372417e-12, 1.0193772e-13, 1.3138541e-14, 2.6982431e-16, -3.3188428e-17, -4.7003352e-18, -3.6565436e-19, -1.9080333e-20, -3.6642205e-22, 5.3189875e-23, 6.1296221e-24, 2.7238543e-25, -5.2278394e-27),
    15: (0.0, -4.3691405e-06, -1.017964e-09, 1.9320458e-09, 6.9362598e-11, 2.394307e-12, 2.0367834e-13, 2.4999125e-14, 2.614109e-15, 2.6995812e-16, 3.2606084e-17, 3.4081542e-18, 6.4615357e-20, -3.1896828e-20, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 3.413312e-06, -1.9647087e-08, 4.6205679e-09, 2.7888041e-10, 9.5082478e-12, 1.4125585e-13, -3.5231064e-15, 9.3775452e-16, 2.4606472e-16, 3.3976416e-17, 4.0586757e-18, 4.660591e-19, -5.9708198e-20, 0.0, 0.0, 0.0, 0.0),
    20: (0.0, 1.2476677e-06, 9.6969697e-08, 3.6379357e-09, -5.7359742e-11, -1.6765241e-11, -1.5099589e-12, -1.00746e-14, 1.4731996e-14, 1.7894239e-15, 6.7264622e-17, -2.6661588e-17, 5.073974e-19, 2.1607785e-20, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d13, d28):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (64.3957, 1.75, (1.738, 32.33)),  # 1
        (40.3939, 9.41, (1.6516, 58.55)),
        (242.5788, d3, None),
        (97.3572, 1.4, (1.834, 37.21)),
        (24.4516, 6.5, None),  # 5
        (229.4787, 3.18, (1.51633, 64.06)),
        (484.2128, 2.5, None),
        (-79.6714, 2.98, (1.48749, 70.24)),
        (33.2118, 5.86, (1.95375, 32.32)),
        (-393.1682, 9.68, None),  # 10
        (-46.4765, 1.01, (1.7725, 49.6)),
        (124.6538, 2.01, (1.84666, 23.78)),
        (-2428.0343, d13, None),
        (0.0, 2.0, None),  # 14: stop
        (35.52, 5.03, (1.6935, 53.2)),  # 15
        (-246.0835, 4.11, None),
        (93.4299, 3.58, (1.902, 25.26)),
        (28.1189, 7.3, (1.43875, 94.66)),
        (-51.2512, 1.43, None),
        (-108.9821, 0.8, (1.59735, 22.3)),  # 20
        (-72.288, 1.0, (1.497, 81.54)),
        (46.4423, 4.57, None),
        (34.2468, 9.4, (1.497, 81.54)),
        (-35.9616, 7.37, None),
        (-34.3304, 1.1, (1.8, 29.84)),  # 25
        (-42.2409, 10.1, None),
        (-20.0001, 1.2, (1.6968, 55.53)),
        (-40.0246, d28, None),
        (-121.8273, 4.5, (1.85478, 24.8)),
        (-71.9803, 26.26, None),  # 30
        (0.0, 3.2, (1.5168, 64.2)),
        (0.0, 1.0, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
