"""US9541730B2/example-2: miniature camera lens, 7 elements, 5.44 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.44 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.037, 0.916, (1.5346, 56.1)),  # 1: stop
    (17.722, 0.056, None),
    (89.558, 0.297, (1.6355, 24)),
    (9.329, 0.397, None),
    (-43.041, 0.579, (1.6355, 24)),  # 5
    (252.636, 0.291, None),
    (-4.082, 0.78, (1.5346, 56.1)),
    (-2.345, 0.037, None),
    (30.893, 0.51, (1.6355, 24)),
    (9.99, 0.208, None),  # 10
    (7.396, 0.561, (1.5346, 56.1)),
    (7.529, 0.236, None),
    (35.369, 0.5, (1.5346, 56.1)),
    (3.585, 0.2, None),
    (0.0, 0.2, (1.5168, 64.2)),  # 15
    (0.0, 0.832, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.278e-03, -1.344e-03, -6.049e-04, -9.928e-04, 5.549e-04, -3.389e-04, -1.053e-04),
    2: (0.0, -7.369e-02, 3.182e-02, -2.362e-04, -2.772e-03, -1.452e-03, -2.374e-04, 3.103e-04),
    3: (0.0, -8.231e-02, 6.611e-02, -5.107e-03, -3.861e-03, -5.837e-04, 5.444e-04, 1.194e-04),
    4: (0.0, -2.913e-02, 4.127e-02, -2.459e-03, -2.343e-03, 1.134e-03, 2.487e-04, 3.403e-04),
    5: (0.0, -5.27e-02, 3.67e-03, -1.855e-03, 9.253e-04, 6.531e-04, 5.241e-05, 3.456e-05),
    6: (0.0, -1.418e-02, 2.764e-03, 6.929e-04, -1.418e-04, -2.387e-05, 2.459e-04, -2.662e-05),
    7: (0.0, 3.184e-02, -6.312e-03, 5.993e-03, -2.065e-04, -3.225e-03, 1.791e-03, -3.069e-04),
    8: (0.0, 9.352e-03, 9.939e-03, -3.373e-04, -3.412e-03, 2.668e-03, -6.963e-04, 5.389e-05),
    9: (0.0, -4.199e-02, 7.392e-03, -5.501e-03, -1.11e-04, 9.072e-04, -2.104e-04, 1.245e-05),
    10: (0.0, -3.196e-02, -8.737e-04, 3.452e-05, 2.494e-05, 1.701e-05, 2.379e-06, -6.898e-07),
    11: (0.0, -3.494e-02, 9.838e-04, 1.285e-04, 1.041e-05, 1.781e-06, 3.14e-07, -1.017e-07),
    12: (0.0, -1.149e-02, 1.483e-04, -8.259e-05, -4.43e-06, -1.733e-06, -1.292e-07, 3.717e-08),
    13: (0.0, -2.715e-02, 8.014e-03, -1.326e-03, 1.028e-04, -1.206e-05, 1.663e-06, -7.748e-08),
    14: (0.0, -4.908e-02, 9.595e-03, -1.765e-03, 2.358e-04, -2.026e-05, 9.64e-07, -1.996e-08),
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
