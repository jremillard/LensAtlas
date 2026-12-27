"""US9341822B2/example-2: miniature camera lens, 6 elements, 4.17 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 4.17 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.64, 0.301, (1.5346, 56.1)),  # 1
    (2.623, 0.1, None),  # 2: stop
    (2.548, 0.731, (1.5346, 56.1)),
    (-3.6, 0.03, None),
    (12.413, 0.25, (1.6355, 24)),  # 5
    (3.003, 0.827, None),
    (-2.554, 0.502, (1.5346, 56.1)),
    (-1.644, 0.008, None),
    (2.582, 0.628, (1.6142, 26)),
    (2.251, 0.43, None),  # 10
    (-2.619, 0.49, (1.5346, 56.1)),
    (-45.373, 0.04, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.695, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -9.029e-02, -3.009e-03, -6.611e-02, 4.776e-02, -2.396e-05, -1.472e-02, 4.271e-03),
    2: (0.0, -8.079e-02, -9.49e-02, -1.944e-02, 2.897e-02, 5.234e-02, -5.654e-02, 1.371e-02),
    3: (0.0, 3.895e-02, -5.51e-02, 6.493e-05, 5.932e-03, 1.95e-02, -1.41e-02, -9.727e-04),
    4: (0.0, 2.831e-02, -2.611e-03, 3.332e-03, -1.855e-02, 4.623e-03, -6.681e-05, -4.902e-04),
    5: (0.0, -1.498e-01, 2.642e-02, -6.17e-04, 1.76e-03, 1.409e-02, -9.566e-03, 2.152e-03),
    6: (0.0, -1.477e-01, 4.201e-02, -2.268e-03, 1.714e-04, -4.848e-03, 7.816e-03, -2.383e-03),
    7: (0.0, 1.46e-01, -9.229e-02, 7.149e-02, -7.807e-02, 5.476e-02, -2.324e-02, 3.971e-03),
    8: (0.0, 7.413e-02, 2.13e-02, -4.373e-03, 2.217e-03, -5.217e-03, 1.817e-03, 4.705e-05),
    9: (0.0, -1.645e-01, 2.898e-02, 1.46e-03, -7.751e-03, 1.221e-03, 2.346e-04, -3.068e-05),
    10: (0.0, -1.742e-01, 4.358e-02, -1.132e-02, 1.136e-03, 2.605e-04, -6.787e-05, 3.043e-06),
    11: (0.0, -1.212e-02, 1.702e-02, -3.251e-03, 5.657e-04, -7.834e-05, 2.636e-06, 3.396e-07),
    12: (0.0, -3.082e-02, 2.153e-02, -5.713e-03, 5.587e-04, 1.227e-05, -5.832e-06, 2.817e-07),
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
