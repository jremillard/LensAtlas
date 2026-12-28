"""US12742945B2/example-3: wide-angle lens, 11 elements, 3.85 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 3.85 / 4.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.681, 1.4, (2.001, 29.1)),  # 1
    (12.236, 11.23, None),
    (54.814, 0.76, (1.854, 40.4)),
    (9.538, 4.71, None),
    (91.244, 0.76, (1.883, 40.8)),  # 5
    (8.241, 5.63, (1.85478, 24.8)),
    (36.217, 7.12, None),
    (0.0, 14.41, (1.51633, 64.1)),
    (0.0, 1.9, None),
    (28.26, 0.78, (1.91082, 35.3)),  # 10
    (11.944, 2.8, (1.5927, 35.3)),
    (-26.153, 0.7, None),
    (0.0, 1.21, None),  # 13: stop
    (0.0, 14.41, (1.95375, 32.3)),
    (0.0, 1.51, None),  # 15
    (16.501, 0.68, (1.90043, 37.4)),
    (12.163, 2.2, (1.43875, 94.7)),
    (-58.748, 1.76, None),
    (21.262, 3.26, (1.43875, 94.7)),
    (-14.448, 0.3, None),  # 20
    (-50.926, 3.13, (1.497, 81.5)),
    (-10.135, 0.6, (1.95375, 32.3)),
    (-59.88, 6.03, None),
    (0.0, 11.46, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.078813, -3.1982e-05, 6.69832e-07, -4.82627e-09),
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
