"""US12099256B2/table-5: miniature camera lens, 7 elements, 3.56 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.56 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.086, 0.485, (1.544, 56.114)),  # 1: stop
    (11.203, 0.215, None),
    (-12.629, 0.221, (1.537, 53.77)),
    (-16.594, 0.081, None),
    (-22.44, 0.294, (1.535, 55.79)),  # 5
    (-8.825, 0.153, None),
    (-30.053, 0.31, (1.671, 20.39)),
    (15.961, 0.213, None),
    (-6.053, 0.709, (1.557, 39.65)),
    (-1.484, 0.08, None),  # 10
    (-7.352, 0.313, (1.671, 20.39)),
    (10.489, 0.311, None),
    (1.257, 0.509, (1.534, 55.77)),
    (0.877, 0.559, None),
    (0.0, 0.265, (1.517, 64.167)),  # 15
    (0.0, 0.354, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.81085, -1.0766e-02, 4.6334e-02, -5.0079e-02, -6.2527e-01, 2.7057e+00, -5.191e+00, 5.3334e+00, -2.8629e+00, 6.312e-01),
    2: (-20.4, -8.1923e-03, -2.2921e-01, 1.1912e+00, -3.9521e+00, 8.1877e+00, -1.0819e+01, 8.8131e+00, -4.0262e+00, 7.8727e-01),
    3: (97.271, -2.6063e-02, -7.8459e-03, 4.3199e-02, 2.4462e-02, -1.9692e-01, 2.0672e-01, -7.4333e-02, 0.0, 0.0),
    4: (25.148, -3.5054e-02, -1.2945e-02, 1.1454e-01, -2.5688e-01, 2.7188e-01, -1.7772e-01, 4.9681e-02, 0.0, 0.0),
    5: (18.895, 2.9264e-03, -1.1292e-02, -3.9999e-02, 3.3185e-01, -8.4338e-01, 1.0265e+00, -5.7376e-01, 7.2025e-02, 3.5244e-02),
    6: (3.1258, 5.4085e-03, -3.2528e-03, -2.1814e-01, 1.0723e+00, -2.4367e+00, 3.1462e+00, -2.3669e+00, 9.6445e-01, -1.6391e-01),
    7: (99.0, -9.1459e-02, 8.1784e-02, -1.0636e+00, 4.1022e+00, -8.7022e+00, 1.1104e+01, -8.5013e+00, 3.5933e+00, -6.4315e-01),
    8: (81.43, -6.2348e-02, -2.0184e-02, -1.2612e-01, 6.1893e-01, -1.1391e+00, 1.1338e+00, -6.4768e-01, 2.0005e-01, -2.5779e-02),
    9: (10.696, -8.6712e-02, 3.371e-02, 1.2134e-01, -7.4623e-02, -1.5235e-01, 2.4988e-01, -1.572e-01, 4.775e-02, -5.8207e-03),
    10: (-3.1648, -1.2318e-01, 2.0758e-01, -2.6961e-01, 2.5137e-01, -1.5913e-01, 6.3455e-02, -1.4027e-02, 1.3354e-03, -1.4468e-05),
    11: (-82.841, 1.9996e-01, -1.2859e-01, 2.8808e-02, -3.1573e-04, -1.4119e-03, 3.6739e-04, -5.5346e-05, 7.0532e-06, -5.1066e-07),
    12: (10.054, 1.7207e-01, -1.2288e-01, 3.6004e-02, -4.0157e-03, -6.4969e-04, 2.8883e-04, -4.1497e-05, 2.8114e-06, -7.5684e-08),
    13: (-6.966, -4.2275e-02, -2.7353e-02, 2.1806e-02, -8.6494e-03, 2.1783e-03, -3.3881e-04, 3.1176e-05, -1.5542e-06, 3.2363e-08),
    14: (-3.8519, -4.1781e-02, -3.5658e-03, 8.0341e-03, -3.8047e-03, 9.4669e-04, -1.3673e-04, 1.149e-05, -5.2018e-07, 9.7853e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13}  # number: front surface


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
