"""US9448387B2/example-5: miniature camera lens, 6 elements, 4.37 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 4.37 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.241, 0.516, (1.5346, 56.1)),  # 1
    (-4.985, 0.126, None),  # 2: stop
    (-6.668, 0.661, (1.5346, 56.1)),
    (-2.148, 0.039, None),
    (-8.367, 0.266, (1.6355, 24)),  # 5
    (3.795, 0.537, None),
    (-2.277, 0.6, (1.6142, 26)),
    (-2.121, 0.079, None),
    (2.976, 1.046, (1.5346, 56.1)),
    (2.478, 0.323, None),  # 10
    (8.693, 0.333, (1.5346, 56.1)),
    (3.718, 0.1, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.804, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -5.24e-02, -3.561e-03, -4.105e-02, 2.229e-02, 1.015e-02, -2.219e-02, 9.826e-03),
    2: (0.0, -2.277e-02, 1.217e-03, -2.958e-02, 1.92e-02, 2.777e-02, -5.131e-02, 2.531e-02),
    3: (0.0, 4.057e-02, -2.331e-02, 2.368e-02, -5.191e-02, 2.219e-02, -5.065e-03, 3.361e-03),
    4: (0.0, -1.999e-02, -2.216e-02, 2.362e-03, 6.018e-04, -7.646e-04, 9.933e-04, -7.473e-04),
    5: (0.0, -1.534e-01, 4.334e-02, 2.356e-02, -2.008e-04, 1.323e-02, -1.464e-02, 3.39e-03),
    6: (0.0, -9.06e-02, 3.803e-02, 1.636e-04, 2.065e-03, -6.81e-03, 6.321e-03, -2.083e-03),
    7: (0.0, 1.571e-01, -1.266e-01, 8.5e-02, -5.769e-02, 1.034e-02, 6.048e-03, -1.843e-03),
    8: (0.0, 2.079e-02, 1.705e-02, -1.366e-02, 1.449e-03, -1.039e-03, 2.668e-04, 2.576e-04),
    9: (0.0, -1.522e-01, 5.417e-02, -2.064e-02, 1.903e-03, -3.774e-04, 1.755e-04, -5.24e-07),
    10: (0.0, -1.234e-01, 2.856e-02, -8.516e-03, 8.785e-04, 2.087e-04, -5.15e-05, 2.699e-06),
    11: (0.0, -1.011e-01, 1.532e-02, 2.44e-04, 2.708e-05, -5.79e-05, 6.509e-06, -1.589e-07),
    12: (0.0, -8.566e-02, 2.416e-02, -3.64e-03, 2.008e-04, 9.192e-06, -1.708e-06, 6.523e-08),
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
