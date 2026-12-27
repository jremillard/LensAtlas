"""US12298479B2/embodiment-4: wide-angle lens, 6 elements, 1.2 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.2 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1.5, 0.552, (1.545, 55.912)),  # 1
    (9.263, 0.205, None),
    (1.249, 0.501, (1.636, 23.785)),
    (1.348, 0.301, None),
    (0.0, -0.011, None),  # 5: stop
    (6.544, 0.435, (1.545, 55.912)),
    (-1.033, 0.325, None),
    (-4.071, 0.349, (1.545, 55.912)),
    (-8.787, 0.1, None),
    (30.384, 0.17, (1.661, 20.412)),  # 10
    (8.134, 0.103, None),
    (0.761, 0.72, (1.535, 55.796)),
    (1.6, 0.276, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.229, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-21.098, 3.1805e-01, -4.7129e-01, 4.6572e-01, -3.1707e-01, 1.5097e-01, -4.9196e-02, 1.0416e-02, -1.2875e-03, 7.0394e-05),
    2: (73.45, 1.6289e+00, -4.4961e+00, 7.8503e+00, -1.1017e+01, 1.5103e+01, -1.8005e+01, 1.5213e+01, -7.7473e+00, 1.7636e+00),
    3: (0.43341, 8.032e-01, -4.4086e+00, 2.378e+01, -1.113e+02, 3.8708e+02, -9.0509e+02, 1.3482e+03, -1.1569e+03, 4.2827e+02),
    4: (5.1655, 5.7855e-01, -2.5073e+00, 4.9298e+01, -5.3627e+02, 4.2202e+03, -2.1295e+04, 6.7279e+04, -1.2495e+05, 1.0289e+05),
    6: (-99.0, 1.1615e-01, 1.6931e+00, -6.201e+01, 1.1871e+03, -1.1962e+04, 6.1021e+04, -1.2367e+05, 0.0, 0.0),
    7: (0.62521, 9.4479e-02, 8.7986e-01, -1.2609e+01, 8.9416e+01, -4.0137e+02, 9.9098e+02, -9.7344e+02, 0.0, 0.0),
    8: (14.279, -1.4791e-01, 4.4443e+00, -3.0855e+01, 1.4758e+02, -5.095e+02, 1.2155e+03, -1.8857e+03, 1.6875e+03, -6.5032e+02),
    9: (89.943, -3.8331e+00, 2.3988e+01, -1.1583e+02, 4.5197e+02, -1.3146e+03, 2.63e+03, -3.3673e+03, 2.4624e+03, -7.7548e+02),
    10: (99.0, -4.5498e+00, 2.0223e+01, -3.4651e+01, -3.0411e+01, 2.8507e+02, -6.6195e+02, 8.0867e+02, -5.2295e+02, 1.4052e+02),
    11: (54.786, -3.469e+00, 1.6236e+01, -4.4179e+01, 8.9956e+01, -1.4064e+02, 1.5691e+02, -1.1337e+02, 4.6704e+01, -8.2756e+00),
    12: (-7.6777, -4.8844e-01, 1.2074e+00, -3.2726e+00, 6.122e+00, -7.0535e+00, 4.9142e+00, -2.0156e+00, 4.4797e-01, -4.1628e-02),
    13: (-3.9181, 1.314e-01, -1.0149e+00, 2.0812e+00, -2.5057e+00, 1.909e+00, -9.2346e-01, 2.734e-01, -4.5046e-02, 3.1573e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
