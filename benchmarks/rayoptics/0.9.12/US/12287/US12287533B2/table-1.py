"""US12287533B2/table-1: wide-angle lens, 7 elements, 2.066 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.066 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (18.2714, 1.1031, (1.78, 49.62)),  # 1
    (5.2036, 3.4087, None),
    (15.75, 0.9, (1.79, 47.25)),
    (4.433, 2.0714, None),
    (162.3933, 4.26, (1.49, 71.4)),  # 5
    (5.8889, 1.9368, None),
    (0.0, 0.0, None),  # 7: stop
    (4.8705, 2.17, (1.67, 56.12)),
    (-8.6212, 1.7421, None),
    (4.67, 2.7, (1.5, 82.1)),  # 10
    (-3.15, 0.9, (1.77, 25.73)),
    (6.83, 0.422, None),
    (4.9, 2.09, (1.59, 61.12)),
    (-21.5574, 0.1485, None),
    (0.0, 0.55, (1.52, 64.21)),  # 15
    (0.0, 1.6805, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.1083, 9.5353e-04, -4.4066e-05, -5.7293e-08, 2.3944e-08, 2.8166e-10),
    4: (-0.1, 1.9106e-03, 5.3923e-05, -4.8911e-07, -1.6732e-07, -7.3545e-10),
    8: (0.8057, -1.3057e-03, -2.4559e-05, 6.6165e-09, -7.4881e-09, 1.0546e-07),
    9: (-15.5425, -1.7463e-03, 2.6432e-04, 1.1092e-05, -4.3984e-06, 5.3271e-07),
    13: (-1.0, -1.7299e-03, -1.8049e-04, 3.6232e-05, -6.5997e-06, 2.1777e-07),
    14: (-135.0504, 1.4724e-03, -2.9475e-04, 4.5532e-05, -6.5758e-06, 3.1989e-07),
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
