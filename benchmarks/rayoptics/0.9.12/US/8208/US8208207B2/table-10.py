"""US8208207B2/table-10: miniature camera lens, 6 elements, 4.217 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.217 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (600.0, 0.65, (1.75501, 51.2)),  # 1
    (4.806, 1.485, None),
    (6.75, 1.428, (1.82115, 24.1)),
    (11.216, 13.68, None),
    (0.0, 0.0, None),  # 5: stop
    (4.513, 1.646, (1.59201, 67)),
    (-15.784, 0.07, None),
    (3.881, 1.031, (1.58313, 59.5)),
    (7.454, 0.5, (2.001, 29.1)),
    (2.817, 2.851, None),  # 10
    (221.402, 1.436, (1.54358, 55.7)),
    (-10.303, 2.424, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.51, None),
    (0.0, 0.5, (1.5168, 64.2)),  # 15
    (0.0, 0.589993, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 5.707e-04, -1.525e-05, 1.248e-08, 2.667e-09, 0.0),
    2: (0.0, -4.634e-04, -2.122e-05, 5.968e-06, -3.274e-07, 0.0),
    3: (0.0, -1.355e-03, -4.641e-05, 8.01e-06, -2.566e-07, 0.0),
    4: (0.0, -1.194e-03, -3.615e-05, 5.956e-06, -2.016e-07, 0.0),
    6: (0.0, -6.73e-04, -2.225e-04, 8.251e-06, 0.0, 0.0),
    7: (0.0, -1.562e-03, 1.088e-04, 0.0, 0.0, 0.0),
    8: (0.0, -2.957e-03, 1.223e-04, 9.61e-06, 0.0, 0.0),
    11: (0.0, 6.515e-04, -1.064e-04, 5.198e-06, -2.419e-07, 5.056e-09),
    12: (0.0, 1.279e-03, -1.416e-04, 5.339e-06, -1.463e-07, 2.063e-09),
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
