"""US12517332B2/example-3: wide-angle lens, 17 elements, -2.81 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = -2.81 / 2.91

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.242, 0.76, (2.00069, 25.5)),  # 1
    (6.44, 2.98, None),
    (7.884, 0.63, (1.8081, 22.8)),
    (4.565, 3.3, None),
    (18.508, 0.44, (1.58313, 59.4)),  # 5
    (3.146, 1.95, None),
    (0.0, 6.31, (1.883, 40.8)),
    (0.0, 0.2, None),
    (0.0, 0.32, None),  # 9: stop
    (16.988, 0.63, (1.85478, 24.8)),  # 10
    (8.205, 3.53, (1.59522, 67.7)),
    (-7.283, 0.94, None),
    (12.557, 5.08, (1.59522, 67.7)),
    (-20.083, 0.13, None),
    (6.975, 3.94, (1.59522, 67.7)),  # 15
    (-20.791, 0.68, None),
    (-8.574, 0.76, (1.85478, 24.8)),
    (5.046, 1.99, None),
    (9.918, 4.95, (2.001, 29.1)),
    (-11.762, 0.39, None),  # 20
    (-19.009, 0.51, (1.738, 32.3)),
    (-147.5, 11.69, None),
    (611.726, 3.39, (2.00069, 25.5)),
    (-21.235, 1.49, None),
    (15.513, 3.19, (1.43875, 94.7)),  # 25
    (-12.3, 0.63, (1.66565, 35.6)),
    (-35.687, 8.91, None),
    (117.232, 0.63, (1.90366, 31.3)),
    (8.1, 3.27, (1.43875, 94.7)),
    (-11.698, 0.2, None),  # 30
    (13.599, 2.61, (1.48749, 70.2)),
    (-222.09, 0.2, None),
    (17.814, 3.05, (1.48749, 70.2)),
    (20.063, 15.15, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -2.93721e-03, -1.02958e-04, 1.04946e-05, -1.6085e-07),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
