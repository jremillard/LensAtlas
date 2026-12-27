"""US9207432B2/example-4: miniature camera lens, 5 elements, 3.981 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.981 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.2048, 0.515, (1.544, 55.9)),  # 1
    (20.00397, 0.029, None),
    (0.0, 0.061, None),  # 3: stop
    (-17.86002, 0.25, (1.632, 23.4)),
    (3.32476, 0.325, None),  # 5
    (-4.99496, 0.3, (1.632, 23.4)),
    (-4.24492, 0.58, None),
    (-2.17568, 0.34, (1.544, 55.9)),
    (-1.21147, 0.25, None),
    (-10.09346, 0.594, (1.544, 55.9)),  # 10
    (1.63382, 0.3, None),
    (0.0, 0.25, (1.517, 64.2)),
    (0.0, 0.463, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-3.9879454, 2.8123464e-01, -1.7250678e-01, 4.3343214e-01, -8.8304434e-01, 1.0963824e+00, -5.5194381e-01),
    2: (-21.0, 3.0173843e-02, -6.3408481e-02, 1.9368589e-01, -2.8772252e-01, 6.5743947e-02, 8.4596523e-02),
    4: (8.9169807, 8.8527938e-02, -1.1055826e-01, 5.6406006e-01, -1.8857657e+00, 3.0171977e+00, -1.7312885e+00),
    5: (9.000009, 3.9010611e-02, 4.3246178e-01, -1.9985378e+00, 5.5961516e+00, -8.4253587e+00, 5.9183141e+00),
    6: (9.0, -1.087011e-01, -2.3259002e-01, 3.9556537e-01, -8.1733574e-01, 7.1401496e-01, -2.4860946e-01),
    7: (7.5305416, -3.0962616e-02, -1.5311983e-01, 3.060719e-01, -4.9459461e-01, 4.621798e-01, -8.9160029e-02),
    8: (1.4188533, 3.9554427e-02, 4.2027757e-01, -7.8090848e-01, 6.0490957e-01, -2.4616608e-01, 4.4979662e-02),
    9: (-6.0472742, -2.0224009e-01, 6.4140505e-01, -7.3710927e-01, 4.0458392e-01, -1.083429e-01, 1.1314658e-02),
    10: (-21.000007, -1.004043e-01, 2.5076903e-02, 1.0169804e-02, -5.5947636e-03, 9.3761572e-04, -5.5277131e-05),
    11: (-11.232233, -7.4387761e-02, 1.6854525e-02, -3.7411057e-03, 4.9755084e-04, -4.3585879e-05, 2.7995917e-06),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
