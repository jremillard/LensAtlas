"""US9146380B2/example-2: miniature camera lens, 7 elements, 7.06 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 7.06 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.376, 1.222, (1.5346, 56.1)),  # 1
    (-42.517, -0.05, None),
    (0.0, 0.113, None),  # 3: stop
    (22.6, 0.3, (1.6355, 24)),
    (5.867, 0.03, None),  # 5
    (9.704, 0.55, (1.5346, 56.1)),
    (-49.191, 0.902, None),
    (-3.593, 0.513, (1.6355, 24)),
    (-3.349, 0.009, None),
    (-140.096, 0.797, (1.6355, 24)),  # 10
    (12.288, 0.37, None),
    (6.574, 1.204, (1.5346, 56.1)),
    (5.977, 0.384, None),
    (9.315, 1.525, (1.5346, 56.1)),
    (4.593, 0.44, None),  # 15
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.345, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -3.965e-03, -3.163e-04, -2.704e-04, -8.336e-06, -1.271e-06, 1.969e-07, 5.583e-08),
    2: (0.0, 1.203e-02, -1.415e-02, 5.161e-03, -9.595e-04, 8.081e-05, -1.836e-06, -4.84e-07),
    4: (0.0, 1.365e-02, -1.977e-02, 7.89e-03, -1.308e-03, 6.801e-05, -2.846e-06, -1.083e-07),
    5: (0.0, 7.248e-03, -1.265e-02, 3.664e-03, -2.756e-04, -3.387e-05, -1.169e-05, 9.552e-07),
    6: (0.0, 1.236e-02, -2.626e-03, 1.167e-03, -4.452e-05, -1.29e-05, -1.228e-06, -1.707e-06),
    7: (0.0, -1.956e-03, 2.108e-03, 7.792e-04, -5.058e-04, 6.916e-05, 7.074e-06, -4.781e-06),
    8: (0.0, -1.579e-02, 1.663e-03, 7.286e-05, -1.883e-04, -1.452e-06, 2.09e-06, 5.824e-07),
    9: (0.0, -7.842e-03, 1.896e-03, 1.18e-04, 1.366e-05, -2.64e-05, 2.516e-07, 2.843e-06),
    10: (0.0, -6.684e-03, -1.414e-03, -7.3e-05, -1.783e-06, -1.157e-06, 4.678e-07, -3.611e-07),
    11: (0.0, -9.334e-03, -7.328e-04, 1.127e-04, 1.688e-06, 1.388e-07, -4.84e-08, -1.301e-09),
    12: (0.0, -1.284e-02, -3.041e-04, -3.322e-06, 1.745e-06, 4.153e-07, 2.627e-08, -4.103e-09),
    13: (0.0, -1.036e-02, -4.358e-05, 2.821e-07, -4.786e-07, 3.614e-08, 1.008e-09, -1.64e-10),
    14: (0.0, -1.983e-02, 1.289e-03, -2.257e-05, -2.681e-07, -5.283e-10, 3.76e-11, 1.055e-11),
    15: (-4.229, -8.594e-03, 4.39e-04, -1.275e-05, 1.463e-07, 1.051e-08, -5.125e-10, 6.372e-12),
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
