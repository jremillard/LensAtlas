"""US8411374B2/example-6: miniature camera lens, 5 elements, 4.84 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.84 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.43, None),  # 1: stop
    (2.459, 0.84, (1.53368, 55.9)),
    (4712.133, 0.1, None),
    (5.241, 0.35, (1.6142, 25.59)),
    (2.189, 0.44, None),  # 5
    (11.914, 0.76, (1.53368, 55.9)),
    (-7.676, 0.41, None),
    (-2.964, 0.9, (1.53368, 55.9)),
    (-1.394, 0.79, None),
    (-10.576, 0.48, (1.53368, 55.9)),  # 10
    (2.263, 0.63, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.44, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.128, 8.70732e-03, -2.89988e-03, 1.39157e-03, 0.0, 0.0),
    3: (-57993359.91, 1.13786e-02, -8.20423e-04, -4.10777e-03, 0.0, 0.0),
    4: (-31.654, -2.05727e-02, 5.21056e-03, -7.92488e-03, -3.84174e-04, 0.0),
    5: (0.406, -5.28881e-02, 1.30847e-02, -3.56975e-03, 1.99139e-05, 0.0),
    6: (0.0, -1.41153e-02, -1.95999e-03, 2.72113e-03, -1.15667e-04, 0.0),
    7: (-9.887, -1.49605e-02, 5.1768e-03, -5.42208e-03, 1.15567e-03, 0.0),
    8: (1.465, -6.20596e-03, 2.29361e-02, -6.34203e-03, 7.2384e-04, 2.78089e-05),
    9: (-1.484, 1.80961e-02, -7.68615e-03, 2.67933e-03, -9.23774e-05, -4.41666e-05),
    10: (8.171, 6.89743e-03, -5.88765e-03, 4.91031e-04, 2.30872e-05, -2.58392e-06),
    11: (-7.117, -1.39411e-02, 1.997e-03, -3.92145e-04, 2.8602e-05, -6.82907e-07),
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
