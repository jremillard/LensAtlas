"""US10663705B2/example-5: camera lens, 11 elements, 16.66 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 16.66 / 1.43

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (55.0, 1.5, (1.51633, 64.14)),  # 1
    (16.152, 6.97, None),
    (29.296, 4.07, (1.84666, 23.78)),
    (101.854, 1.2, (1.437, 95)),
    (19.616, 15.89, None),  # 5
    (-17.432, 4.87, (1.59551, 39.24)),
    (25.0, 5.57, (1.618, 63.33)),
    (-92.125, 1.1, None),
    (0.0, 1.4, None),  # 9: stop
    (37.422, 5.35, (1.7432, 49.34)),  # 10
    (-48.463, 0.2, None),
    (97.641, 5.22, (1.437, 95)),
    (-36.29, 1.06, None),
    (67.175, 1.2, (1.85478, 24.8)),
    (22.469, 6.38, None),  # 15
    (27.99, 5.5, (1.79952, 42.22)),
    (1083.136, 2.64, None),
    (42.272, 1.2, (1.84666, 23.78)),
    (26.765, 4.83, None),
    (108.668, 2.99, (1.85135, 40.1)),  # 20
    (-83.062, 16.0, None),
    (0.0, 4.0, (1.51633, 64.14)),
    (0.0, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.05263e-07, 1.50467e-09, 0.0, 0.0),
    2: (-0.478, 1.44855e-06, 4.07338e-09, 0.0, 0.0),
    10: (0.0, -6.18215e-06, 1.05767e-08, -1.01733e-12, 0.0),
    11: (0.0, 1.41829e-05, 4.00552e-09, 1.28494e-11, 0.0),
    21: (0.0, 6.95815e-06, -7.2739e-09, 1.20429e-10, -1.47139e-13),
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
