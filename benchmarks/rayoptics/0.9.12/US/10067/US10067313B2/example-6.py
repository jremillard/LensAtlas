"""US10067313B2/example-6: miniature camera lens, 7 elements, 3.37 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 3.37 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.754, 0.343, (1.5346, 56.1)),  # 1
    (1.779, 0.096, None),  # 2: stop
    (2.057, 0.5, (1.5346, 56.1)),
    (-5.203, 0.03, None),
    (8.41, 0.25, (1.6355, 24)),  # 5
    (3.2, 0.403, None),
    (-1.58, 0.346, (1.5346, 56.1)),
    (-1.643, 0.047, None),
    (-10.498, 0.47, (1.5346, 56.1)),
    (-1.513, 0.06, None),  # 10
    (5.245, 0.342, (1.6355, 24)),
    (4.341, 0.168, None),
    (-3.342, 0.365, (1.5346, 56.1)),
    (2.33, 0.25, None),
    (0.0, 0.2, (1.5168, 64.2)),  # 15
    (0.0, 0.597, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.251e-01, 1.669e-01, -6.668e-01, 9.053e-01, -5.258e-01, -1.012e-01, 1.986e-01),
    2: (0.0, -3.204e-01, 4.458e-01, -3.063e+00, 6.788e+00, -5.061e+00, -1.504e+00, 2.998e+00),
    3: (0.0, -1.54e-01, -1.263e-01, -7.686e-01, 1.771e+00, -6.823e-01, -1.56e-01, -3.715e-02),
    4: (0.0, -2.584e-01, -2.428e-02, 1.69e-01, 3.337e-01, -7.684e-01, 3.283e-01, 1.218e-01),
    5: (0.0, -2.665e-01, -4.28e-01, 1.683e+00, -2.114e+00, 5.449e-01, 1.011e+00, -5.988e-01),
    6: (0.0, -2.117e-02, -4.541e-01, 1.283e+00, -1.782e+00, 9.159e-01, 1.749e-01, -2.109e-01),
    7: (0.0, 1.878e-01, -2.029e-01, 3.026e-01, 4.645e-02, -5.625e-01, 3.66e-01, -2.208e-02),
    8: (0.0, 1.055e-01, -1.02e-01, 9.764e-02, -3.036e-02, 1.045e-05, 6.11e-04, 7.31e-03),
    9: (0.0, -1.538e-02, 9.087e-02, -1.159e-01, 4.385e-02, 4.559e-03, -6.675e-03, 2.121e-04),
    10: (0.0, 1.028e-01, 5.866e-02, 1.504e-02, -1.355e-02, -1.586e-03, 3.238e-04, 1.121e-04),
    11: (0.0, -1.681e-01, 1.559e-02, -2.368e-03, 1.331e-02, -5.693e-04, -1.351e-03, -1.707e-04),
    12: (0.0, -2.149e-01, 5.93e-02, 1.207e-03, -3.015e-03, 2.723e-04, 1.587e-04, -3.731e-05),
    13: (0.0, -6.768e-02, 9.771e-02, -3.986e-02, 1.101e-02, -3.971e-03, 1.268e-03, -1.682e-04),
    14: (0.0, -1.604e-01, 1.128e-01, -6.563e-02, 2.48e-02, -5.899e-03, 7.955e-04, -4.663e-05),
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
