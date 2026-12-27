"""US9448386B2/example-1: miniature camera lens, 7 elements, 8.04 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 8.04 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.533, 1.315, (1.5346, 56.1)),  # 1
    (32.14, 0.067, None),  # 2: stop
    (9.059, 0.365, (1.6355, 24)),
    (4.42, 0.076, None),
    (5.948, 0.701, (1.5346, 56.1)),  # 5
    (18.226, 1.016, None),
    (-3.745, 0.33, (1.6355, 24)),
    (-4.94, 0.101, None),
    (30.217, 1.053, (1.6355, 24)),
    (20.289, 0.394, None),  # 10
    (4.406, 1.095, (1.5346, 56.1)),
    (5.672, 0.698, None),
    (7.325, 1.425, (1.6355, 24)),
    (3.753, 0.44, None),
    (0.0, 0.3, (1.5168, 64.2)),  # 15
    (0.0, 0.53, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.83e-03, 1.363e-04, -1.227e-04, 2.595e-07, -2.79e-07, -8.28e-08, 8.141e-09),
    2: (0.0, 1.28e-02, -1.457e-02, 5.183e-03, -9.113e-04, 5.259e-05, 5.804e-06, -7.418e-07),
    3: (0.0, 1.459e-02, -2.057e-02, 7.412e-03, -1.296e-03, 9.735e-05, 1.62e-06, -5.796e-07),
    4: (0.0, 5.572e-03, -1.275e-02, 3.429e-03, -3.506e-04, 1.621e-06, -4.572e-07, 1.498e-07),
    5: (0.0, 5.066e-03, -3.926e-03, 1.347e-03, -1.231e-04, -2.627e-07, 9.933e-07, -4.663e-08),
    6: (0.0, -3.072e-03, 7.384e-04, 9.673e-04, -3.384e-04, 2.739e-05, 5.139e-06, -9.157e-07),
    7: (0.0, -1.163e-02, 1.853e-03, -8.807e-07, -2.749e-05, -1.385e-05, 1.477e-06, 3.064e-07),
    8: (0.0, -1.143e-02, 2.318e-03, 5.775e-06, 7.657e-06, -8.628e-07, -1.81e-06, 6.733e-07),
    9: (0.0, -5.674e-03, -6.296e-04, 4.171e-05, -8.677e-06, -3.752e-07, 8.901e-08, -2.474e-08),
    10: (0.0, -6.851e-03, -1.387e-04, 5.738e-05, -3.989e-06, 2.015e-07, -1.889e-09, -1.03e-09),
    11: (0.0, -1.075e-02, -1.82e-05, 2.366e-06, 5.268e-07, -4.773e-09, 4.042e-10, -9.365e-11),
    12: (0.0, -5.711e-03, -3.528e-04, 3.504e-05, -1.708e-06, 3.413e-08, 1.354e-10, -1.309e-11),
    13: (0.0, -2.086e-02, 1.367e-03, -3.316e-05, -2.029e-08, 5.364e-09, 2.437e-11, 2.91e-12),
    14: (-6.723, -8.556e-03, 4.592e-04, -1.667e-05, 2.942e-07, 1.15e-08, -6.75e-10, 8.82e-12),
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
