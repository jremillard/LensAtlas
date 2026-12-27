"""US8917454B2/example-1: zoom lens, 5 elements, 6.96 to 19.69 mm, f/4.05 to 6.22. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d11
    1: (6.96, 4.05, 19.18, 7.8),
    2: (19.69, 6.22, 2.05, 20.28),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (-8.1226025, 2.8527533e-03, -4.1473757e-04, 1.1199128e-04, 2.3620192e-05, -1.2231466e-05, -1.5116175e-06, 6.9957609e-07, 1.7009286e-08, -1.8368261e-08, 1.287568e-09),
    2: (-0.3804248, 1.3047539e-03, 1.9281865e-03, -1.1017867e-03, 4.1238273e-04, -6.2883982e-05, -2.2860711e-06, 7.0291982e-07, 7.4810093e-08, 1.581769e-08, -4.6616729e-09),
    4: (-0.9544247, 8.2616248e-05, -6.5096304e-04, 3.9845953e-04, -1.252073e-04, 4.5479129e-06, 3.9213839e-06, -2.360496e-07, -5.0184152e-08, -9.199882e-09, 2.1005738e-09),
    6: (-7.3422506, -7.0098873e-04, 2.9006712e-03, -1.2675233e-03, 2.8848355e-04, 4.0291067e-05, -8.9289567e-06, -1.3182102e-05, 3.1220073e-06, 0.0, 0.0),
    8: (-10.9709349, 3.6107114e-03, -1.2306536e-03, 9.4348643e-04, -4.25787e-04, -1.3836334e-04, 1.2562966e-05, 3.7573813e-05, -6.6154532e-06, 0.0, 0.0),
    9: (-2.3798846, 3.8373369e-03, 7.4428967e-04, 1.8179553e-04, -5.1888543e-04, -5.9873513e-05, 2.7863066e-05, 1.9831185e-05, -1.9975453e-06, 0.0, 0.0),
    10: (-1.5982977, 3.1690869e-03, -1.1018539e-04, -2.5170759e-04, -1.3571412e-05, -1.2394601e-05, -3.2572811e-06, -3.7427885e-06, 4.1063227e-06, 0.0, 0.0),
    11: (-2.4767948, 2.8761485e-03, -1.4342275e-03, 1.3243839e-04, 3.9758109e-06, -2.1589979e-05, -5.7942241e-06, 1.5121874e-06, 1.4766951e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-45.7782, 1.5, (1.53389, 56)),  # 1
        (5.6, 2.6, None),
        (9.3453, 2.0, (1.63355, 23.6)),
        (15.9288, d4, None),
        (0.0, 0.4, None),  # 5: stop
        (7.6622, 2.8, (1.53389, 56)),
        (-11.1702, 0.23, None),
        (-93.6, 0.8, (1.63355, 23.6)),
        (10.0, 2.76, None),
        (-14.0449, 1.3, (1.53389, 56)),  # 10
        (-7.5692, d11, None),
        (0.0, 0.8, (1.5168, 64.2)),
        (0.0, 6.81, None),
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
