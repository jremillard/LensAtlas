"""US9261673B2/example-4: camera lens, 7 elements, 11.52 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 11.52 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.117, 1.025, (1.5346, 56.1)),  # 1
    (-53.792, -0.065, None),
    (0.0, 0.121, None),  # 3: stop
    (33.647, 0.385, (1.6355, 24)),
    (6.316, 0.111, None),  # 5
    (11.172, 0.746, (1.5346, 56.1)),
    (261.521, 0.961, None),
    (-4.905, 1.202, (1.5346, 56.1)),
    (-4.564, 0.1, None),
    (-63.334, 1.035, (1.6355, 24)),  # 10
    (-18.755, 2.149, None),
    (8.382, 1.036, (1.6355, 24)),
    (5.211, 1.755, None),
    (7.275, 0.599, (1.5346, 56.1)),
    (4.224, 0.7, None),  # 15
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 1.259, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -2.207e-03, -6.989e-05, -7.646e-05, 6.537e-06, -4.816e-07, -8.199e-08, 3.638e-09),
    2: (0.0, 1.851e-02, -1.657e-02, 5.668e-03, -9.618e-04, 3.914e-05, 9.359e-06, -9.285e-07),
    4: (0.0, 2.025e-02, -2.097e-02, 7.489e-03, -1.365e-03, 7.992e-05, 1.014e-05, -1.285e-06),
    5: (0.0, 1.323e-02, -1.195e-02, 2.773e-03, -3.309e-04, 9.229e-06, 1.525e-06, 2.021e-08),
    6: (0.0, 1.386e-02, -7.321e-03, 1.465e-03, -1.613e-04, 1.051e-05, 4.523e-07, -7.458e-08),
    7: (0.0, -4.107e-03, -6.095e-04, 2.313e-04, -1.564e-05, -1.063e-06, -4.057e-07, 1.971e-08),
    8: (0.0, -7.452e-03, 2.441e-04, 1.544e-04, -4.022e-05, -1.261e-07, 2.097e-07, 2.056e-08),
    9: (0.0, -1.153e-03, 4.274e-04, -1.137e-05, 5.141e-07, -1.679e-06, 6.825e-08, 2.075e-08),
    10: (0.0, -2.008e-03, -5.326e-04, -6.927e-05, 3.698e-06, -9.083e-07, -2.415e-08, 2.387e-09),
    11: (0.0, -2.664e-03, -4.928e-04, 6.485e-06, -1.39e-06, 2.179e-08, 2.943e-09, 2.577e-11),
    12: (0.0, -7.128e-03, -1.704e-06, -2.063e-06, 3.368e-07, 1.676e-08, 5.661e-10, -9.29e-11),
    13: (0.0, -7.959e-03, 1.161e-04, 1.846e-06, -1.411e-07, 2.493e-09, -4.883e-11, -1.244e-12),
    14: (0.0, -1.477e-02, 4.361e-04, 2.104e-07, 9.535e-08, -2.529e-09, -4.606e-10, 1.104e-11),
    15: (-5.017, -8.878e-03, 3.107e-04, -7.809e-06, 1.765e-07, 8.693e-09, -5.836e-10, 8.814e-12),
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
