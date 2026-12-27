"""US9285568B2/example-12: miniature camera lens, 6 elements, 3.907 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.907 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.215, 0.586, (1.5305, 55.7)),  # 1: stop
    (-16.001, 0.04, None),
    (-19.914, 0.689, (1.5305, 55.7)),
    (-1.894, 0.04, None),
    (110.845, 0.174, (1.6504, 21.54)),  # 5
    (2.034, 0.41, None),
    (-2.037, 0.34, (1.5305, 55.7)),
    (-2.418, 0.04, None),
    (3.154, 0.4, (1.6504, 21.54)),
    (6.321, 0.862, None),  # 10
    (2.485, 0.416, (1.5305, 55.7)),
    (1.137, 0.213, None),
    (0.0, 0.11, (1.5168, 64.2)),
    (0.0, 0.41, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-4.69086, 9.56192e-03, -4.89387e-02, -1.19331e-02, -3.56104e-03, 0.0),
    2: (7.76372, -2.17577e-03, -6.49003e-02, 2.29409e-02, -1.04127e-02, 0.0),
    3: (29.9254, 8.50216e-02, -2.17514e-02, 3.40663e-02, -1.71691e-02, 0.0),
    4: (-25.8992, -1.64728e-02, 2.92108e-02, -5.25552e-03, -2.42607e-02, 9.86832e-03),
    5: (-30.0, -6.51574e-02, -1.48804e-02, 3.40029e-02, -1.3166e-02, 5.60362e-03),
    6: (-29.9988, 7.37406e-04, -2.07376e-02, 3.72348e-02, -6.29135e-03, 7.25589e-03),
    7: (-3.69637, 4.4141e-02, 3.9251e-02, -1.09568e-02, 5.67624e-03, -2.27384e-03),
    8: (-0.553028, 1.39339e-02, 5.79893e-02, 3.6992e-03, 1.13789e-03, -3.54903e-03),
    9: (-11.3375, -3.23746e-02, 1.145e-02, -5.05187e-03, 2.42356e-03, -7.35152e-04),
    10: (-30.0, -1.25811e-02, -9.91519e-03, 7.52712e-03, -1.88064e-03, 4.19551e-05),
    11: (-29.9996, -2.08204e-01, 4.24484e-02, 3.75553e-03, -3.52807e-03, 5.01065e-04),
    12: (-6.59703, -9.45557e-02, 2.98475e-02, -7.19328e-03, 1.00713e-03, -7.18496e-05),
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
