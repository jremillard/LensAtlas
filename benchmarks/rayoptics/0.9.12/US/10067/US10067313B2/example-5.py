"""US10067313B2/example-5: miniature camera lens, 7 elements, 3.33 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 3.33 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.998, 0.312, (1.5346, 56.1)),  # 1
    (2.029, 0.079, None),  # 2: stop
    (2.212, 0.529, (1.5346, 56.1)),
    (-3.987, 0.031, None),
    (12.215, 0.25, (1.6355, 24)),  # 5
    (3.749, 0.629, None),
    (-2.154, 0.407, (1.5346, 56.1)),
    (-1.267, 0.039, None),
    (5.866, 0.333, (1.6355, 24)),
    (5.255, 0.06, None),  # 10
    (3.137, 0.298, (1.5346, 56.1)),
    (2.173, 0.193, None),
    (11397.59, 0.297, (1.5346, 56.1)),
    (2.258, 0.2, None),
    (0.0, 0.2, (1.5168, 64.2)),  # 15
    (0.0, 0.447, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.273e-01, 1.508e-01, -6.904e-01, 9.804e-01, -4.571e-01, -1.739e-01, 1.781e-01),
    2: (0.0, -2.502e-01, 3.963e-01, -3.044e+00, 7.055e+00, -4.876e+00, -2.735e+00, 4.031e+00),
    3: (0.0, -8.921e-02, -1.497e-01, -6.485e-01, 1.685e+00, -5.815e-01, -4.625e-01, 1.919e-01),
    4: (0.0, -2.203e-01, -1.224e-02, 3.919e-02, 5.267e-01, -7.603e-01, 4.83e-02, 3.557e-01),
    5: (0.0, -2.164e-01, -5.134e-01, 1.864e+00, -2.257e+00, 7.562e-01, 7.189e-01, -4.85e-01),
    6: (0.0, -2.237e-02, -4.625e-01, 1.272e+00, -1.689e+00, 9.042e-01, 8.765e-02, -1.767e-01),
    7: (0.0, 1.892e-01, -8.488e-02, 1.915e-01, -6.353e-03, -4.467e-01, 4.821e-01, -1.72e-01),
    8: (0.0, 1.858e-01, 5.304e-02, 1.167e-01, -6.23e-02, -1.436e-02, -1.115e-03, 5.918e-03),
    9: (0.0, -1.667e-01, 1.096e-01, -8.725e-02, 1.457e-02, -4.883e-03, -7.03e-03, 4.503e-03),
    10: (0.0, -1.637e-01, 6.542e-02, -2.581e-02, -1.078e-02, 2.408e-03, 1.127e-03, 4.3e-04),
    11: (0.0, -2.019e-01, -3.117e-03, 2.04e-02, -7.931e-05, 4.201e-04, -7.934e-05, -1.698e-04),
    12: (0.0, -1.885e-01, 3.279e-02, 1.241e-03, -2.764e-03, -2.67e-04, 1.32e-04, 2.895e-05),
    13: (0.0, -1.08e-01, 9.773e-02, -4.668e-02, 1.088e-02, -3.651e-03, 1.346e-03, -1.71e-04),
    14: (0.0, -2.023e-01, 1.308e-01, -6.847e-02, 2.473e-02, -5.88e-03, 7.92e-04, -4.567e-05),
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
