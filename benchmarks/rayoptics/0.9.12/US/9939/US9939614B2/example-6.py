"""US9939614B2/example-6: miniature camera lens, 6 elements, 4.81 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 4.81 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.842, 0.575, (1.5346, 56.1)),  # 1
    (7.266, 0.335, None),  # 2: stop
    (-4.093, 0.388, (1.5346, 56.1)),
    (-1.804, 0.05, None),
    (-3.756, 0.529, (1.6355, 23.9)),  # 5
    (14.204, 0.25, None),
    (8.1, 0.412, (1.5346, 56.1)),
    (4.557, 0.287, None),
    (4.075, 0.832, (1.6142, 26)),
    (3.525, 0.137, None),  # 10
    (2.845, 1.16, (1.5346, 56.1)),
    (2.837, 0.25, None),
    (0.0, 0.2, (1.5168, 64.2)),
    (0.0, 0.598, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 2.565e-03, -7.583e-03, 5.292e-03, 7.267e-03, -1.791e-02, 8.414e-03, -1.337e-03),
    2: (0.0, -8.223e-03, -1.262e-02, 7.831e-03, 6.333e-03, -9.244e-04, -2.581e-02, 2.177e-02),
    3: (0.0, -5.651e-02, 1.536e-01, -3.153e-01, 4.294e-01, -2.195e-01, -2.262e-02, 4.223e-02),
    4: (0.0, 1.18e-01, -1.005e-01, 1.029e-01, -6.2e-02, 4.647e-02, -3.884e-02, 3.229e-03),
    5: (0.0, 6.45e-02, -1.594e-01, 1.428e-01, -6.683e-02, -7.35e-02, 1.102e-01, -5.785e-02),
    6: (0.0, -4.423e-02, -2.042e-03, -8.354e-03, 1.835e-02, -3.205e-03, -6.587e-03, 2.947e-03),
    7: (0.0, -5.452e-02, -1.95e-04, 6.967e-03, 5.352e-03, -1.721e-03, 3.532e-04, -7.046e-05),
    8: (0.0, -9.743e-02, 7.161e-03, 2.532e-05, 3.199e-04, 4.7e-06, -3.275e-05, 2.53e-04),
    9: (0.0, -4.425e-02, -2.57e-02, 4.511e-03, -3.12e-04, -3.774e-03, 1.613e-03, -4.085e-04),
    10: (0.0, -6.716e-02, 4.534e-03, -2.137e-03, -5.641e-06, 1.019e-04, 2.893e-06, 9.273e-07),
    11: (0.0, -1.273e-01, 6.786e-03, 2.283e-03, 1.014e-04, -7.45e-06, -5.377e-06, -3.593e-07),
    12: (0.0, -5.471e-02, 1.899e-03, 6.8e-04, -1.062e-04, 2.142e-06, 1.033e-07, -9.696e-09),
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
