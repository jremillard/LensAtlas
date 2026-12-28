"""US9557528B2/example-4: miniature camera lens, 5 elements, 6.34 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
IMAGE_RADIUS = -7.96
STOP = 8
EPD = 6.34 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1
    (4.823, 1.02, (1.5447, 56.2)),
    (22.519, 0.1, None),
    (26.718, 0.5, (1.6347, 23.9)),
    (7.373, 0.1, None),  # 5
    (8.576, 1.06, (1.5447, 56.2)),
    (-20.787, 0.12, None),
    (0.0, 0.54, None),  # 8: stop
    (-215.025, 1.81, (1.5447, 56.2)),
    (-3.552, 0.1, None),  # 10
    (-3.125, 0.48, (1.6347, 23.9)),
    (-4.964, 1.28, None),
    (0.0, 0.3, (1.5163, 64.1)),
    (0.0, 2.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.98021, -1.355e-03, -2.1549e-04, -1.1299e-05, 1.5262e-07, 1.664e-08),
    3: (-47.977, -1.0976e-03, 1.0689e-04, -5.6468e-07, -1.5273e-06, 2.4576e-08),
    4: (25.389, 2.9782e-04, -2.0468e-04, -1.9191e-07, 4.278e-06, -1.3211e-07),
    5: (2.0238, 1.055e-04, -1.7248e-04, 3.4116e-05, -1.0149e-05, 1.3595e-06),
    6: (11.217, 5.1395e-04, 1.1592e-03, -2.1566e-06, -5.9504e-06, 0.0),
    7: (-18.723, 2.3481e-03, 7.8826e-04, -3.812e-05, 4.3611e-06, 0.0),
    9: (50.0, -3.7361e-03, -3.9584e-04, -5.0882e-04, 1.756e-04, -4.6005e-05),
    10: (0.66095, -2.2804e-03, 4.4448e-04, -4.0727e-05, 7.6468e-06, -2.5651e-06),
    11: (-1.1279, 4.9302e-03, -1.2008e-04, 8.3824e-06, 7.823e-08, 8.0519e-07),
    12: (-5.9055, 4.4021e-03, -1.0967e-04, -1.7941e-05, 2.9445e-06, -2.018e-08),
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
sm.ifcs[-1].profile_cv = 1 / IMAGE_RADIUS
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
