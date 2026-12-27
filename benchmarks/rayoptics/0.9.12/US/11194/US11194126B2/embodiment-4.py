"""US11194126B2/embodiment-4: wide-angle lens, 5 elements, 0.62 mm, f/1.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.62 / 1.79

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.862, 0.351, (1.631, 21.3)),  # 1
    (1.154, 1.216, None),
    (1.163, 0.308, (1.641, 19.5)),
    (0.989, 0.211, None),
    (0.0, 0.143, None),  # 5: stop
    (2.219, 0.765, (1.535, 56)),
    (-0.529, 0.02, None),
    (0.745, 0.2, (1.641, 19.5)),
    (0.511, 0.332, None),
    (2.143, 0.553, (1.567, 28.2)),  # 10
    (1.831, 0.221, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (55.87, 2.5847e-02, -3.8685e-03, 4.7948e-04, -1.8089e-05, -4.5986e-07, 0.0, 0.0),
    2: (-2.3253, 4.0296e-03, -7.6994e-03, 1.7496e-03, -1.6697e-04, 5.9688e-06, 0.0, 0.0),
    3: (-8.9408, 3.7876e-02, -1.44e+00, 4.9836e+00, -8.0387e+00, 5.013e+00, 0.0, 0.0),
    4: (-0.51335, -2.5223e-01, 3.8499e+00, -4.8742e+00, 1.0992e+01, 0.0, 0.0, 0.0),
    6: (-21.981, -3.2925e-02, 8.0594e-02, -3.4908e-01, -1.4673e-01, 3.5327e-01, 0.0, 0.0),
    7: (-0.90191, 1.9331e-01, -6.6642e-03, -2.4362e+00, 6.8626e+00, -6.4605e+00, 0.0, 0.0),
    8: (-5.9772, -3.0013e-02, -8.7705e-01, 1.7281e+00, -4.6036e+00, 6.2652e+00, -2.7298e+00, 0.0),
    9: (-3.5127, -2.1029e-01, 2.7146e-01, -1.0522e+00, 8.2068e-01, 1.7667e-01, -2.1883e-01, -2.2208e-01),
    10: (1.3772, -2.3673e-01, 3.8384e-01, 1.974e-01, -8.7111e-01, 3.4971e-01, 3.5914e-01, 8.9232e-01),
    11: (1.0766, -1.0591e+00, 5.179e-01, 2.9257e+00, -7.3576e+00, 7.9494e+00, -4.2436e+00, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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
