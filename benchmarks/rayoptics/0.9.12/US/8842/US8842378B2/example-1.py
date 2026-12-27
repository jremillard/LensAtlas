"""US8842378B2/example-1: miniature camera lens, 4 elements, 4.708 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.708 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.798, 0.6906, (1.5247, 56.2)),
    (-4.031, 0.08, None),
    (-2.759, 0.28, (1.6142, 26)),
    (-154.385, 1.0937, None),  # 5
    (-1.687, 0.5709, (1.585, 29)),
    (-2.002, 0.05, None),
    (1.418, 0.5241, (1.5247, 56.2)),
    (1.211, 0.7, None),
    (0.0, 0.3, (1.51633, 64.12)),  # 10
    (0.0, 0.9933, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.571017, -3.342315e-02, -4.586463e-02, 2.73e-02, -4.766587e-02, 0.0, 0.0, 0.0),
    3: (-25.20942, -4.90961e-02, -5.11966e-02, 8.254607e-02, -3.449533e-02, 0.0, 0.0, 0.0),
    4: (-0.1059182, 3.141603e-03, -2.682348e-02, -6.913735e-03, 2.460075e-02, 3.442312e-02, 6.872702e-03, -4.015291e-02),
    5: (-48633.59, -1.262516e-02, -1.940305e-02, -3.192435e-02, 3.606677e-03, 2.010626e-02, 1.704966e-02, -2.626204e-02),
    6: (-5.716084, -9.223254e-02, -5.833441e-02, -5.171274e-02, -7.519929e-02, -3.126697e-02, 2.246523e-02, 1.403221e-02),
    7: (0.9654409, 2.802955e-02, -8.131358e-04, -2.209322e-02, 2.622822e-03, 2.621381e-03, 1.033431e-03, 5.31906e-04),
    8: (-3.500065, -1.424412e-01, 3.164511e-02, 9.201159e-04, -1.043757e-03, -5.19996e-05, 3.130281e-05, -8.138176e-07),
    9: (-3.218878, -1.319913e-01, 3.749502e-02, -5.269001e-03, -2.571854e-04, 1.170692e-04, 4.428978e-06, -2.562172e-06),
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
