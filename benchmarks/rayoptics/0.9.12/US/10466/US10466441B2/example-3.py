"""US10466441B2/example-3: miniature camera lens, 7 elements, 3.37 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 3.37 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.68, 0.386, (1.5346, 56.1)),  # 1
    (2.599, 0.104, None),  # 2: stop
    (3.0, 0.626, (1.5346, 56.1)),
    (-1.962, 0.078, None),
    (-3.345, 0.25, (1.6355, 24)),  # 5
    (2.882, 0.238, None),
    (-2.871, 0.452, (1.5346, 56.1)),
    (-1.267, 0.05, None),
    (11.98, 0.486, (1.6355, 24)),
    (9.931, 0.17, None),  # 10
    (4.056, 0.3, (1.5346, 56.1)),
    (3.372, 0.157, None),
    (-23.911, 0.31, (1.5346, 56.1)),
    (2.38, 0.2, None),
    (0.0, 0.2, (1.5168, 64.2)),  # 15
    (0.0, 0.414, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -8.241e-02, 1.518e-01, -6.952e-01, 8.909e-01, -4.931e-01, -1.811e-01, 2.666e-01),
    2: (0.0, -2.275e-01, 3.836e-01, -3.017e+00, 6.945e+00, -4.983e+00, -2.666e+00, 4.176e+00),
    3: (0.0, -1.432e-01, -1.337e-01, -6.04e-01, 1.794e+00, -6.104e-01, -7.571e-01, 2.584e-01),
    4: (0.0, -1.073e-01, -5.463e-02, -4.255e-03, 5.463e-01, -6.893e-01, -1.21e-02, 1.85e-01),
    5: (0.0, -2.576e-01, -4.667e-01, 1.903e+00, -2.336e+00, 6.689e-01, 7.776e-01, -4.608e-01),
    6: (0.0, -7.944e-02, -4.418e-01, 1.276e+00, -1.711e+00, 8.974e-01, 6.691e-02, -1.087e-01),
    7: (0.0, 2.513e-01, -1.421e-01, 1.263e-01, -1.827e-02, -4.186e-01, 5.029e-01, -1.843e-01),
    8: (0.0, 1.919e-01, 7.248e-02, 1.153e-01, -6.76e-02, -2.09e-02, -5.478e-03, 9.951e-03),
    9: (0.0, -1.001e-01, 9.987e-02, -9.297e-02, 1.434e-02, 1.058e-05, -2.628e-03, 2.872e-03),
    10: (0.0, -1.569e-01, 5.735e-02, -1.942e-02, -9.047e-03, 1.646e-03, 4.727e-04, 5.869e-04),
    11: (0.0, -2.248e-01, 1.366e-03, 2.158e-02, 1.515e-04, 6.444e-04, -3.185e-05, -2.051e-04),
    12: (0.0, -1.554e-01, 2.774e-02, 2.233e-03, -2.424e-03, -2.127e-04, 1.357e-04, 1.991e-05),
    13: (0.0, -1.038e-01, 9.883e-02, -4.721e-02, 1.096e-02, -3.591e-03, 1.353e-03, -1.801e-04),
    14: (0.0, -1.99e-01, 1.305e-01, -6.81e-02, 2.478e-02, -5.877e-03, 7.925e-04, -4.58e-05),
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
