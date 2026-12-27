"""US10670837B2/embodiment-4: wide-angle lens, 6 elements, 3.54 mm, f/1.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.54 / 1.54

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.239, 0.355, (1.81, 40.9)),  # 1
    (8.897, 0.083, None),
    (0.0, -0.044, None),  # 3: stop
    (4.861, 0.2, (1.669, 19.5)),
    (2.464, 0.222, None),  # 5
    (6.673, 1.025, (1.694, 56.3)),
    (-3.413, 0.299, None),
    (-2.939, 0.2, (1.614, 26)),
    (-4.874, 0.033, None),
    (2.825, 0.219, (1.582, 30.2)),  # 10
    (3.325, 0.508, None),
    (0.0, 0.542, (1.544, 56)),
    (0.0, 0.153, None),
    (2.785, 0.805, (1.511, 56.8)),
    (1.587, 0.45, None),  # 15
    (0.0, 0.1, (1.517, 64.2)),
    (0.0, 0.152, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.6627, -1.3028e-02, -7.8175e-04, -1.5728e-02, 9.9294e-03, -2.5309e-03, 6.1144e-04, 0.0),
    2: (-44.508, -1.373e-02, 5.3831e-02, -1.3673e-01, 1.3055e-01, -5.8312e-02, 1.0862e-02, 0.0),
    4: (-90.0, 2.8662e-02, 9.6071e-03, -9.317e-02, 9.6671e-02, -4.2207e-02, 5.6544e-03, 0.0),
    5: (-5.8753, -1.6069e-02, 5.831e-02, -8.6054e-02, 6.4309e-02, -2.6232e-02, 4.3294e-03, 0.0),
    6: (-90.0, 1.5106e-02, -3.7387e-02, 3.4617e-02, -3.2419e-02, 1.6724e-02, -3.2013e-03, 0.0),
    7: (-27.674, -1.4675e-01, 8.4298e-02, -6.9479e-02, 5.045e-02, -2.6186e-02, 7.7148e-03, -9.8177e-04),
    8: (0.11853, -1.1085e-02, -6.9238e-02, 1.2845e-01, -8.5423e-02, 2.7277e-02, -3.5568e-03, 0.0),
    9: (-90.0, -5.0487e-02, -2.261e-02, 5.9691e-02, -4.0769e-02, 1.2174e-02, -1.4616e-03, 0.0),
    10: (-1.3113, -1.5792e-02, -2.5501e-02, 1.1276e-02, -7.9622e-03, 2.8014e-03, -5.9061e-04, 0.0),
    11: (-13.33, 4.4684e-02, -3.113e-02, 4.0257e-03, 1.1396e-03, -3.2914e-04, 1.5261e-05, 0.0),
    12: (0.0, 9.8207e-02, -1.0136e-01, 4.2245e-02, -1.1576e-02, 2.2289e-03, -2.0047e-04, -4.4847e-06),
    13: (0.0, 1.1834e-01, -8.3122e-02, 2.9908e-02, -6.7021e-03, 9.3468e-04, -7.4862e-05, 2.6317e-06),
    14: (-2.9829, -9.0891e-02, 2.4941e-02, -3.0942e-03, -2.2239e-04, 1.2027e-04, -1.3285e-05, 4.875e-07),
    15: (-0.95069, -1.3053e-01, 4.2361e-02, -1.0206e-02, 1.6059e-03, -1.5418e-04, 8.0701e-06, -1.749e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 14}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
