"""US9541730B2/example-3: miniature camera lens, 7 elements, 6.32 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.32 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.081, 0.68, (1.5346, 56.1)),  # 1: stop
    (20.921, 0.08, None),
    (70.779, 0.29, (1.6355, 24)),
    (8.233, 1.201, None),
    (-7.147, 0.343, (1.6355, 24)),  # 5
    (-10.623, 0.221, None),
    (-6.248, 0.414, (1.5346, 56.1)),
    (-3.507, 0.047, None),
    (17.703, 0.51, (1.6355, 24)),
    (8.206, 0.283, None),  # 10
    (11.066, 0.677, (1.5346, 56.1)),
    (8.979, 0.247, None),
    (33.195, 0.963, (1.5346, 56.1)),
    (3.725, 0.2, None),
    (0.0, 0.2, (1.5168, 64.2)),  # 15
    (0.0, 0.628, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 2.316e-03, -6.966e-04, -8.666e-04, -8.91e-04, 7.588e-04, -3.174e-04, -3.121e-04),
    2: (0.0, -6.708e-02, 3.193e-02, 1.178e-04, -3.199e-03, -1.616e-03, -1.742e-04, 3.39e-04),
    3: (0.0, -7.504e-02, 6.484e-02, -7.363e-03, -4.744e-03, -6.707e-04, 6.906e-04, 3.379e-04),
    4: (0.0, -5.473e-03, 4.021e-02, -4.702e-03, -2.717e-03, 1.284e-03, 3.257e-04, 7.159e-05),
    5: (0.0, -3.325e-02, 7.261e-03, 4.647e-04, 1.109e-03, 2.867e-04, -1.887e-05, -2.57e-05),
    6: (0.0, -4.105e-02, 3.279e-05, 1.9e-03, 2.365e-04, 3.118e-05, 2.388e-04, -2.065e-05),
    7: (0.0, -9.376e-03, -1.369e-02, 7.969e-03, -4.465e-06, -3.255e-03, 1.808e-03, -2.768e-04),
    8: (0.0, -6.996e-03, 1.005e-02, -1.165e-03, -3.518e-03, 2.675e-03, -6.821e-04, 5.876e-05),
    9: (0.0, -2.105e-02, 2.209e-03, -4.117e-03, -1.343e-04, 8.072e-04, -2.255e-04, 1.704e-05),
    10: (0.0, -1.872e-02, -1.529e-03, -4.349e-05, 1.085e-05, 1.56e-05, 2.371e-06, -6.171e-07),
    11: (0.0, -3.607e-02, 1.638e-03, 1.66e-04, 1.373e-05, 1.855e-06, 2.7e-07, -1.163e-07),
    12: (0.0, -1.004e-02, -8.471e-04, 9.471e-05, 2.438e-06, -1.674e-06, -1.484e-07, 2.57e-08),
    13: (0.0, -2.975e-02, 8.262e-03, -1.318e-03, 1.029e-04, -1.209e-05, 1.657e-06, -7.825e-08),
    14: (0.0, -4.975e-02, 9.427e-03, -1.767e-03, 2.35e-04, -2.032e-05, 9.663e-07, -1.916e-08),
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
