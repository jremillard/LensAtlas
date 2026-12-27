"""US9335514B2/embodiment-4: wide-angle lens, 5 elements, 1.34 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.34 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.005, 0.378, (1.634, 23.8)),  # 1
    (0.573, 0.381, None),
    (0.0, -0.022, None),  # 3: stop
    (1.541, 0.398, (1.544, 55.9)),
    (-1.623, 0.071, None),  # 5
    (-5.964, 0.25, (1.634, 23.8)),
    (2.258, 0.047, None),
    (-3.947, 0.474, (1.544, 55.9)),
    (-0.528, 0.03, None),
    (0.828, 0.3, (1.535, 56.3)),  # 10
    (0.499, 0.35, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.05, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.04, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.73534, 1.354e-01, -1.5628e-01, 1.4904e+00, -5.8527e+00, 1.091e+01, -6.6247e+00, 1.2368e-02),
    2: (-8.6362, 5.4854e+00, -2.2658e+01, 1.0684e+02, -2.183e+02, 5.7669e+02, -5.3064e-06, 8.0049e-08),
    4: (-10.226, 1.5556e-01, -6.4947e+00, 4.6677e+01, -3.2981e+02, -5.8951e-06, -5.3058e-06, -3.538e-07),
    5: (11.221, -2.7135e+00, 4.8651e+00, -2.5903e-01, -2.866e+01, -3.6477e-06, -5.0071e-06, -3.5265e-07),
    6: (0.28401, -4.3874e+00, 1.1214e+01, -2.0543e+01, 8.6116e+01, -1.7337e+02, -5.0624e-06, -3.6231e-07),
    7: (-34.716, -1.357e+00, 4.229e+00, -6.7035e+00, 1.9774e+00, 4.4428e+00, 3.3413e-06, 1.2808e-05),
    8: (-73.157, 5.2842e-01, -3.0216e+00, 1.8008e+01, -5.9469e+01, 1.0583e+02, -7.8205e+01, 2.1806e+00),
    9: (-1.6811, -1.4406e-01, 3.0819e-01, 1.8359e+00, -9.212e-01, 5.7421e+00, -1.7221e+00, -1.1805e+01),
    10: (-0.78354, -1.5398e+00, 2.7935e+00, -3.0159e+00, -7.0704e-01, 5.0966e+00, -4.4663e+00, 1.254e+00),
    11: (-3.5596, -9.1077e-01, 2.3658e+00, -4.1661e+00, 4.4397e+00, -2.8773e+00, 1.0651e+00, -1.7586e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
