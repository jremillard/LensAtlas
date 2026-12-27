"""US10915997B2/example-3: miniature camera lens, 5 elements, 3.53 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.53 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.212, None),  # 1: stop
    (1.629, 0.65, (1.534, 55.6)),
    (-7.642, 0.02, None),
    (19.134, 0.34, (1.635, 23.9)),
    (2.227, 0.384, None),  # 5
    (10.008, 0.4, (1.534, 55.6)),
    (-126.498, 0.431, None),
    (-60.893, 0.79, (1.534, 55.6)),
    (-0.95, 0.14, None),
    (-3.677, 0.4, (1.534, 55.6)),  # 10
    (0.974, 0.385, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.39, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    2: (0.0, 0.0, 1.5849e-02, 0.0, -1.4502e-02, 0.0, 4.2777e-02, 0.0, -4.1199e-02, 0.0, -8.4563e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 0.0, 7.0374e-02, 0.0, -2.4449e-02, 0.0, -8.7094e-02, 0.0, -5.6022e-03, 0.0, 2.2519e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -1e+01),
    4: (0.0, -3.537e-03, 9.0027e-03, -1.2498e-02, 7.8503e-02, 3.1259e-03, -1.5439e-01, -5.6386e-02, 5.8834e-02, 2.7122e-02, 1.8896e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -2.8991e+00),
    5: (0.0, 3.1653e-03, 2.8643e-02, 1.6382e-02, 5.0353e-02, 1.3981e-02, -8.3866e-02, -3.0217e-02, 7.5479e-02, 6.6378e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -8.5685e+00),
    6: (0.0, 1.5714e-04, -6.4173e-02, -6.0121e-02, 6.3786e-02, -6.4536e-03, -2.9234e-02, -1.2663e-02, 2.2628e-02, 2.1636e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -7.2314e+00),
    7: (8.4383, 3.5831e-02, -1.6296e-01, 7.6234e-02, -9.4044e-03, -3.571e-02, -3.0963e-03, 5.0124e-03, 5.4675e-03, 1.8718e-03, -1.128e-03, -1.0045e-02, 1.3789e-02, 1.9922e-02, -1.4596e-02, 0.0, 0.0, 0.0, 0.0),
    8: (-9.5486, -1.4109e-02, 1.9564e-02, -8.7918e-02, 6.5409e-02, 1.2689e-02, -2.6775e-02, -1.9387e-02, 4.1786e-03, 5.7807e-03, 4.6109e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-5.6552, -5.1854e-02, -6.4078e-02, 8.275e-02, 1.3239e-02, -1.7105e-02, -6.5723e-03, 1.0898e-03, 8.5728e-04, 9.5311e-04, 2.8228e-05, -2.341e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-5.5934, -4.1054e-02, -5.9365e-02, 1.0556e-02, 1.7985e-02, 2.1956e-04, -3.8891e-04, -2.9174e-04, -2.0441e-04, -1.6231e-05, 4.9236e-06, 2.7451e-06, 1.8287e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-6.359, -9.0854e-02, -1.0835e-02, 2.6099e-02, -5.5353e-03, -5.9039e-04, -8.5084e-04, 4.0804e-05, 6.8171e-05, -6.9678e-06, 1.5095e-06, -7.4312e-07, 4.2161e-07, 1.967e-07, 2.3538e-07, -1.1398e-07, -2.0405e-08, 4.2887e-10, 4.2627e-09),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
