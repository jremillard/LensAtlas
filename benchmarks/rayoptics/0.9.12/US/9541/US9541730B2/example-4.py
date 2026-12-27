"""US9541730B2/example-4: miniature camera lens, 7 elements, 6.58 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.58 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.094, 0.709, (1.5346, 56.1)),  # 1: stop
    (18.265, 0.091, None),
    (149.869, 0.286, (1.6355, 24)),
    (8.321, 0.332, None),
    (-44.743, 0.474, (1.6355, 24)),  # 5
    (631.923, 1.233, None),
    (-12.494, 0.352, (1.5346, 56.1)),
    (-4.802, 0.037, None),
    (20.999, 0.51, (1.6355, 24)),
    (8.539, 0.294, None),  # 10
    (12.428, 0.58, (1.5346, 56.1)),
    (8.742, 0.303, None),
    (22.998, 0.523, (1.5346, 56.1)),
    (3.749, 0.2, None),
    (0.0, 0.2, (1.5168, 64.2)),  # 15
    (0.0, 0.867, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -7.892e-04, -1.001e-03, -1.142e-03, -1.165e-03, 6.915e-04, -2.917e-04, -2.805e-04),
    2: (0.0, -7.015e-02, 3.117e-02, -4.145e-04, -3.478e-03, -1.637e-03, -1.442e-04, 3.801e-04),
    3: (0.0, -7.109e-02, 6.425e-02, -7.337e-03, -4.771e-03, -7.589e-04, 6.636e-04, 3.497e-04),
    4: (0.0, -1.703e-02, 4.106e-02, -5.205e-03, -2.994e-03, 1.503e-03, 5.453e-04, 1.614e-04),
    5: (0.0, -4.694e-02, 4.353e-03, 6.064e-04, 1.506e-03, 5.856e-04, 1.643e-04, 1.317e-04),
    6: (0.0, -3.486e-02, 1.909e-03, 2.397e-03, 2.932e-04, -1.362e-05, 1.947e-04, -3.844e-05),
    7: (0.0, -1.544e-02, -1.15e-02, 7.726e-03, -3.196e-04, -3.36e-03, 1.78e-03, -2.839e-04),
    8: (0.0, -9.514e-03, 8.817e-03, -1.361e-03, -3.56e-03, 2.668e-03, -6.826e-04, 6.002e-05),
    9: (0.0, -1.786e-02, 6.056e-03, -4.587e-03, -2.595e-04, 8.166e-04, -2.182e-04, 1.859e-05),
    10: (0.0, -1.829e-02, -1.818e-03, -9.221e-05, 9.675e-06, 1.59e-05, 2.459e-06, -5.978e-07),
    11: (0.0, -3.668e-02, 1.601e-03, 1.713e-04, 1.451e-05, 1.972e-06, 2.845e-07, -1.146e-07),
    12: (0.0, -7.337e-03, -8.988e-04, 7.228e-05, 2.606e-07, -1.753e-06, -1.417e-07, 2.78e-08),
    13: (0.0, -3.009e-02, 8.104e-03, -1.311e-03, 1.031e-04, -1.212e-05, 1.653e-06, -7.866e-08),
    14: (0.0, -5.724e-02, 9.863e-03, -1.759e-03, 2.354e-04, -2.034e-05, 9.676e-07, -1.898e-08),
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
