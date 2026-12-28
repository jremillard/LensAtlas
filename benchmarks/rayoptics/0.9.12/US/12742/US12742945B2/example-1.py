"""US12742945B2/example-1: wide-angle lens, 11 elements, 5.59 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 5.59 / 4.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (40.212, 2.0, (1.91082, 35.3)),  # 1
    (12.305, 9.23, None),
    (23.956, 1.09, (1.854, 40.4)),
    (12.069, 3.85, None),
    (32.411, 1.09, (1.90043, 37.4)),  # 5
    (9.048, 4.18, (1.85478, 24.8)),
    (14.719, 7.49, None),
    (0.0, 13.0, (1.51633, 64.1)),
    (0.0, 2.0, None),
    (14.807, 0.8, (2.001, 29.1)),  # 10
    (9.141, 4.0, (1.62004, 36.3)),
    (-32.731, 1.0, None),
    (0.0, 2.0, None),  # 13: stop
    (0.0, 13.0, (1.51633, 64.1)),
    (0.0, 1.97, None),  # 15
    (50.909, 0.97, (2.001, 29.1)),
    (19.691, 3.01, (1.497, 81.5)),
    (-30.051, 0.0, None),
    (12.552, 6.53, (1.43875, 94.7)),
    (-16.148, 0.3, None),  # 20
    (-17.94, 3.21, (1.59522, 67.7)),
    (-11.478, 0.86, (2.001, 29.1)),
    (-80.041, 2.05, None),
    (0.0, 11.46, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-0.0946957, -2.0028e-05, 1.39815e-07, -2.65465e-09),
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
