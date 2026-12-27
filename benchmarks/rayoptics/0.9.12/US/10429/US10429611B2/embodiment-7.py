"""US10429611B2/embodiment-7: miniature camera lens, 7 elements, 4.34 mm, f/1.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.34 / 1.72

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.392, None),  # 1: stop
    (1.984, 0.446, (1.545, 56.1)),
    (3.08, 0.097, None),
    (2.369, 0.23, (1.669, 19.5)),
    (1.804, 0.3, None),  # 5
    (0.0, -0.214, None),
    (2.702, 0.58, (1.545, 56.1)),
    (-43.564, 0.4, None),
    (-56.1, 0.28, (1.669, 19.5)),
    (13.634, 0.227, None),  # 10
    (-3.872, 0.465, (1.584, 28.2)),
    (-4.52, 0.049, None),
    (1.376, 0.33, (1.544, 56)),
    (1.872, 0.746, None),
    (3.094, 0.38, (1.544, 56)),  # 15
    (1.429, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.267, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.1478, 1.243e-02, 6.8056e-03, -1.0037e-02, 5.9223e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (2.0957, -8.3251e-02, 1.5301e-01, -2.2798e-01, 1.4508e-01, -3.2987e-02, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, -1.797e-01, 2.7411e-01, -3.8794e-01, 3.0326e-01, -1.0542e-01, 1.1751e-02, 0.0, 0.0, 0.0),
    5: (-6.0265, -8.2367e-02, 2.1921e-01, -4.6663e-01, 4.7409e-01, -2.1414e-01, 3.4759e-02, 0.0, 0.0, 0.0),
    7: (0.0, -7.0206e-02, 1.396e-01, -3.1456e-01, 3.1678e-01, -1.3668e-01, 2.1598e-02, 0.0, 0.0, 0.0),
    8: (-1.0, -3.2411e-02, -1.2863e-02, 1.4607e-02, -1.3908e-02, 9.6822e-03, -2.1195e-03, -1.4669e-04, 0.0, 0.0),
    9: (-63.885, -1.0844e-01, -6.5821e-02, -1.4465e-02, 1.7526e-01, -1.7042e-01, 7.2082e-02, -1.2908e-02, 0.0, 0.0),
    10: (0.0000000000000016597, -2.9264e-03, -1.717e-01, 2.0549e-01, -1.8709e-01, 1.4245e-01, -6.2108e-02, 1.0885e-02, 0.0, 0.0),
    11: (-41.371, 1.1168e-01, -1.3646e-01, 1.1398e-01, -1.1652e-01, 7.578e-02, -2.4765e-02, 3.0155e-03, -3.3386e-06, 2.029e-07),
    12: (-18.945, -1.2316e-01, 1.2316e-01, -6.1193e-02, 8.0798e-04, 9.2014e-03, -3.1859e-03, 3.9274e-04, 0.0, 0.0),
    13: (-6.1327, 6.1926e-02, -1.2582e-01, 6.0342e-02, -1.7882e-02, 3.2936e-03, -7.7307e-04, 1.319e-04, 0.0, 0.0),
    14: (-1.799, 6.2873e-02, -1.4973e-01, 9.4719e-02, -3.4673e-02, 7.5965e-03, -9.2127e-04, 4.7033e-05, 0.0, 0.0),
    15: (-3.9894, -3.2692e-01, 2.2478e-01, -1.1344e-01, 3.8849e-02, -7.9543e-03, 8.2717e-04, -1.9303e-05, 0.0, 0.0),
    16: (-5.4651, -2.0154e-01, 1.5507e-01, -9.4599e-02, 4.0247e-02, -1.1631e-02, 2.1858e-03, -2.5137e-04, 1.5917e-05, -4.2254e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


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
