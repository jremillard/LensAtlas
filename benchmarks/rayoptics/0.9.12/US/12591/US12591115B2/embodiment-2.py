"""US12591115B2/embodiment-2: wide-angle lens, 5 elements, 2.58 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 380.0
STOP = 1
EPD = 2.58 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.108, None),  # 1: stop
    (1.48187, 0.432, (1.545, 56.1)),
    (5.7871, 0.226, None),
    (0.0, 0.108, None),
    (-29.6322, 0.279, (1.669, 19.5)),  # 5
    (8.4224, 0.078, None),
    (-5.8827, 0.588, (1.544, 56)),
    (-6.9661, 0.082, None),
    (1.95766, 0.312, (1.544, 56)),
    (8.0543, 0.199, None),  # 10
    (0.68318, 0.33, (1.544, 56)),
    (0.53829, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.348, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (0.0, -3.94480663e-02, 1.04080248e+00, -1.87073318e+01, 1.7026425e+02, -8.97906099e+02, 2.79110521e+03, -4.96080697e+03, 4.51950309e+03, -1.53536998e+03, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -2.85524015e-02, -2.41130037e+00, 4.09208444e+01, -4.08211217e+02, 2.41071476e+03, -8.66782009e+03, 1.86056644e+04, -2.19177036e+04, 1.09095568e+04, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -2.40319148e-01, 3.62206116e-01, -1.41959265e+01, 1.11816349e+02, -4.54809881e+02, 1.01260486e+03, -1.17620348e+03, 5.63286136e+02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 1.51163874e-01, -1.9644954e+00, 6.45133087e+00, -1.13650268e+01, 8.72725639e+00, 5.94383776e+00, -2.27140127e+01, 2.31388027e+01, -8.44893447e+00, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 2.06596276e-01, -7.96655994e-01, -2.83414314e+00, 3.7095737e+01, -1.62852183e+02, 4.38744731e+02, -7.93199539e+02, 9.57055133e+02, -7.34838421e+02, 3.23430015e+02, -6.19519584e+01, 0.0, 0.0, 0.0),
    8: (0.0, 3.77550777e-01, -6.06807105e+00, 2.57676477e+01, -6.92803918e+01, 1.22118497e+02, -1.25899056e+02, 3.73186466e+01, 8.44528687e+01, -1.30000525e+02, 8.56099774e+01, -2.8458046e+01, 3.88410486e+00, 0.0, 0.0),
    9: (0.0, 9.23598086e-01, -4.20136582e+00, 1.33730043e+01, -3.15858076e+01, 5.06688873e+01, -5.52544279e+01, 4.14252883e+01, -2.13147128e+01, 7.32960117e+00, -1.55210569e+00, 1.48074972e-01, 1.0904436e-02, -4.18522447e-03, 3.0879978e-04),
    10: (0.0, -8.56073368e-02, 3.86661853e+00, -1.33900353e+01, 2.37298625e+01, -2.69594674e+01, 2.12088698e+01, -1.19174963e+01, 4.82010316e+00, -1.39038637e+00, 2.78460589e-01, -3.67078732e-02, 2.85794927e-03, -9.93709185e-05, 0.0),
    11: (-1.02865, -1.63576108e+00, 2.63091382e+00, -4.13794452e+00, 5.05530894e+00, -4.18631557e+00, 2.31104174e+00, -8.54134335e-01, 2.090618e-01, -3.22486369e-02, 2.6642725e-03, -2.98237584e-05, -1.29376893e-05, 7.52237848e-07, 0.0),
    12: (-0.994995, -1.68878306e+00, 2.61251663e+00, -3.49270181e+00, 3.59958664e+00, -2.74700575e+00, 1.54979495e+00, -6.51371684e-01, 2.0518216e-01, -4.84471485e-02, 8.49438135e-03, -1.07874274e-03, 9.4177799e-05, -5.06677231e-06, 1.26613524e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
