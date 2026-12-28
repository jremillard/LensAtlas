"""US12517332B2/example-4: wide-angle lens, 15 elements, -2.86 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = -2.86 / 2.91

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.242, 0.76, (1.90043, 37.4)),  # 1
    (4.008, 2.05, None),
    (5.555, 0.44, (1.854, 40.4)),
    (3.009, 2.0, None),
    (0.0, 5.5, (1.883, 40.8)),  # 5
    (0.0, 0.43, None),
    (0.0, 0.32, None),  # 7: stop
    (-30.167, 0.63, (1.85478, 24.8)),
    (7.401, 3.03, (1.59522, 67.7)),
    (-5.087, 2.12, None),  # 10
    (12.999, 3.53, (1.59522, 67.7)),
    (-10.648, 0.13, None),
    (6.09, 3.49, (1.59522, 67.7)),
    (-108.693, 0.53, None),
    (-14.041, 0.76, (1.85478, 24.8)),  # 15
    (4.357, 2.12, None),
    (15.662, 3.41, (2.001, 29.1)),
    (-9.852, 11.45, None),
    (0.0, 0.51, (1.738, 32.3)),
    (13.54, 2.59, None),  # 20
    (226.286, 2.48, (2.00069, 25.5)),
    (-18.842, 0.22, None),
    (11.937, 3.04, (1.43875, 94.7)),
    (-39.539, 8.91, None),
    (30.955, 0.63, (1.90366, 31.3)),  # 25
    (6.481, 4.68, (1.43875, 94.7)),
    (-18.151, 2.37, None),
    (9.458, 6.55, (1.48749, 70.2)),
    (-18.776, 0.2, None),
    (7.45, 1.17, (1.48749, 70.2)),  # 30
    (4.461, 13.65, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 4.97833e-04, -1.19457e-04, 1.99968e-05, -1.14524e-06),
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
