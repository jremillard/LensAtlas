"""US10067313B2/example-1: miniature camera lens, 7 elements, 3.44 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 3.44 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.255, 0.317, (1.5346, 56.1)),  # 1
    (2.436, 0.065, None),  # 2: stop
    (2.4, 0.5, (1.5346, 56.1)),
    (-8.336, 0.071, None),
    (5.37, 0.25, (1.6355, 24)),  # 5
    (2.997, 0.436, None),
    (-1.358, 0.315, (1.5346, 56.1)),
    (-1.506, 0.048, None),
    (57.269, 0.557, (1.5346, 56.1)),
    (-1.579, 0.072, None),  # 10
    (6.586, 0.39, (1.6355, 24)),
    (5.835, 0.197, None),
    (-3.293, 0.359, (1.5346, 56.1)),
    (2.281, 0.3, None),
    (0.0, 0.2, (1.5168, 64.2)),  # 15
    (0.0, 0.601, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.114e-01, 1.716e-01, -6.753e-01, 9.113e-01, -4.349e-01, -1.715e-01, 2.03e-01),
    2: (0.0, -2.098e-01, 4.528e-01, -3.217e+00, 6.995e+00, -4.687e+00, -2.463e+00, 3.568e+00),
    3: (0.0, -4.97e-02, -1.5e-01, -7.221e-01, 1.724e+00, -6.829e-01, -6.475e-01, 6.175e-01),
    4: (0.0, -2.271e-01, -7.422e-02, 3.681e-02, 4.386e-01, -6.822e-01, 3.633e-01, 1.075e-01),
    5: (0.0, -2.983e-01, -5.158e-01, 1.744e+00, -2.258e+00, 1.053e+00, 8.637e-01, -7.917e-01),
    6: (0.0, -7.205e-02, -4.15e-01, 1.298e+00, -1.771e+00, 8.587e-01, 2.137e-01, -2.201e-01),
    7: (0.0, 2.681e-01, -2.03e-01, 2.977e-01, 5.153e-02, -5.83e-01, 3.652e-01, -1.807e-02),
    8: (0.0, 1.636e-01, -1.044e-01, 1.139e-01, -4.936e-02, 4.089e-03, -5.458e-03, 7.198e-03),
    9: (0.0, -2.036e-02, 1.008e-01, -9.426e-02, 3.535e-02, 4.329e-03, -6.757e-03, 8.93e-04),
    10: (0.0, 9.355e-02, 6.215e-02, 7.676e-03, -9.918e-03, -4.698e-04, -2.538e-04, 2.68e-04),
    11: (0.0, -9.058e-02, 1.506e-02, -7.881e-03, 7.829e-03, -5.24e-04, -3.709e-04, -1.445e-04),
    12: (0.0, -1.402e-01, 4.012e-02, 1.525e-03, -2.457e-03, -1.461e-05, 1.635e-04, -3.523e-05),
    13: (0.0, -6.802e-02, 1.037e-01, -4.345e-02, 1.099e-02, -3.796e-03, 1.273e-03, -1.683e-04),
    14: (0.0, -1.616e-01, 1.157e-01, -6.605e-02, 2.465e-02, -5.885e-03, 8.025e-04, -4.741e-05),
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
