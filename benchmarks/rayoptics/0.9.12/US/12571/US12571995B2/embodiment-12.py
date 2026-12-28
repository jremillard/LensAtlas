"""US12571995B2/embodiment-12: miniature camera lens, 4 elements, 8.64 mm, f/2.05. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 8.64 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.074, None),  # 1: stop
    (2.5365, 1.982, (1.545, 56.1)),
    (-7.4508, 0.182, None),
    (7.7304, 0.313, (1.614, 25.6)),
    (1.9574, 1.07, None),  # 5
    (0.0, 0.1, (1.517, 64.2)),
    (0.0, 1.088, None),
    (0.0, 0.466, None),
    (-7.7179, 0.558, (1.686, 18.4)),
    (-5.0896, 0.029, None),  # 10
    (-5.4036, 0.569, (1.544, 56)),
    (-55.0839, 0.492, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.934, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-4.571607, 3.39653681e-02, -6.19221093e-03, 1.55558148e-03, -2.14528631e-04, 1.38491676e-05, 3.23982577e-07, 0.0, 0.0, 0.0),
    3: (-18.45429, 7.25195018e-04, 6.90627133e-03, -3.77745226e-03, 1.0013312e-03, -1.27580327e-04, 5.97308578e-06, 0.0, 0.0, 0.0),
    4: (5.480658, -1.05521135e-01, 8.21520701e-02, -4.12732867e-02, 1.27198123e-02, -2.13320931e-03, 1.46312273e-04, 0.0, 0.0, 0.0),
    5: (-6.474913, -1.8815e-02, 3.07096865e-02, -3.43550553e-03, -6.74062362e-03, 4.10517055e-03, -6.19568271e-04, 0.0, 0.0, 0.0),
    9: (-8.281599, -6.27554935e-02, 7.74768024e-02, -2.53326317e-01, 4.2869112e-01, -4.54500888e-01, 2.9923688e-01, -1.17292023e-01, 2.44581218e-02, -2.00006336e-03),
    10: (-12.97406, -1.98398982e-01, 5.64597814e-01, -1.15872239e+00, 1.43859549e+00, -1.12970087e+00, 5.62759798e-01, -1.71678548e-01, 2.90549459e-02, -2.06972546e-03),
    11: (8.838421, -2.20480217e-01, 7.07532291e-01, -1.39976068e+00, 1.70799165e+00, -1.3217627e+00, 6.50325966e-01, -1.96621636e-01, 3.31587013e-02, -2.37328502e-03),
    12: (98.99919, -4.53396228e-02, 2.47517412e-02, -2.57663565e-02, 2.0024868e-02, -1.04153732e-02, 3.37121328e-03, -6.35085125e-04, 5.9735321e-05, -1.80360874e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 9, 4: 11}  # number: front surface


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
