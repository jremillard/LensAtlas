"""US10935763B2/embodiment-3: miniature camera lens, 6 elements, 4.032 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.032 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.16, None),  # 1: stop
    (2.115, 0.445, (1.5449, 55.93)),
    (10.48, 0.035, None),
    (4.336, 0.316, (1.9229, 18.9)),
    (3.435, 0.339, None),  # 5
    (-4.611, 0.22, (1.6713, 19.24)),
    (-41.826, 0.039, None),
    (6.292, 0.524, (1.5352, 56.09)),
    (-8.495, 0.777, None),
    (-74.606, 0.611, (1.713, 53.87)),  # 10
    (-2.288, 0.845, None),
    (-1.572, 0.2, (1.5352, 56.09)),
    (6.488, 0.158, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.36018, 4.2909e-03, 1.0552e-02, -2.6527e-02, 1.7872e-02, -4.3411e-03, -3.3914e-03, -1.1255e-03),
    3: (-188.28, -1.6692e-03, -3.6699e-03, 1.0503e-02, -7.4447e-03, -9.7351e-03, 5.7773e-04, -9.1222e-04),
    4: (-4.5291, -1.7319e-02, 1.0137e-02, 1.0624e-02, 2.0002e-03, -1.9855e-03, -4.2806e-03, 1.6771e-03),
    5: (5.1184, -3.8841e-02, -1.4928e-02, 1.0579e-03, -1.3241e-03, -1.0821e-04, 2.6934e-03, -5.6027e-03),
    6: (11.034, -8.9231e-03, -5.4317e-02, -2.0243e-03, 5.9624e-03, -2.0639e-02, -2.3506e-02, 2.8537e-02),
    7: (774.67, -5.0726e-02, 3.7091e-02, 1.2275e-02, -1.6895e-02, 3.3354e-03, -3.8106e-03, 2.9443e-03),
    8: (-48.013, -9.7499e-02, 5.7043e-02, -1.4826e-03, -3.2649e-03, -4.3529e-04, -2.4672e-04, 3.5355e-04),
    9: (-63.898, -6.7267e-02, -8.2723e-03, -2.503e-03, 2.9877e-03, 3.7187e-04, 4.6783e-04, 1.9821e-04),
    10: (1290.4, -7.4074e-03, 2.9248e-03, -3.028e-03, 4.0447e-04, -2.423e-05, -3.8451e-06, 2.5956e-06),
    11: (-0.35915, 2.5086e-02, 4.9275e-03, -1.8205e-03, 2.4277e-04, -3.3853e-06, -1.7485e-07, -1.046e-07),
    12: (-2.9711, -3.7146e-02, 7.7038e-03, 1.1595e-04, -6.5469e-05, -7.8017e-06, 1.586e-06, -6.1988e-08),
    13: (3.1865, -3.2575e-02, 3.9211e-03, -3.215e-04, 7.8329e-06, -4.0012e-06, 7.1181e-07, -3.7893e-08),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
