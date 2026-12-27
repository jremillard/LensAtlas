"""US11841486B2/example-17: camera lens, 16 elements, 32.299 mm, f/1.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 32.299 / 1.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-336.27458, 2.2, (1.48749, 70.24)),  # 1
    (38.98761, 15.631, None),
    (-46.53554, 2.21, (1.59551, 39.24)),
    (249.77972, 5.766, (1.883, 39.22)),
    (-160.59902, 0.8, None),  # 5
    (276.62948, 8.35, (2.00069, 25.46)),
    (-81.3689, 3.916, None),
    (-63.06549, 2.21, (1.69895, 30.13)),
    (135.70322, 3.841, (1.883, 39.22)),
    (422.33573, 1.5, None),  # 10
    (102.34565, 15.415, (1.43875, 94.66)),
    (-44.71698, 2.2, (1.85896, 22.73)),
    (-77.19256, 0.1, None),
    (101.83391, 9.311, (1.59282, 68.62)),
    (-119.76934, 5.583, None),  # 15
    (69.07462, 5.899, (1.95906, 17.47)),
    (449.86569, 0.6, None),
    (33.09295, 10.662, (1.59282, 68.62)),
    (-150.72672, 1.7, (1.85896, 22.73)),
    (26.86774, 6.577, None),  # 20
    (0.0, 8.31, None),  # 21: stop
    (-28.9291, 1.8, (1.68948, 31.02)),
    (419.1525, 1.784, None),
    (124.99078, 6.834, (1.883, 39.22)),
    (-19.93892, 1.22, (1.5927, 35.31)),  # 25
    (40.55156, 6.493, (1.8707, 40.73)),
    (-53.64933, 14.463, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    22: (0.0, 3.5406543e-05, 7.0264041e-06, -1.1816569e-06, -2.2756224e-07, 3.4450831e-08, 5.4529188e-09, -8.2702494e-10, -8.7833902e-11, 1.3514381e-11, 8.989023e-13, -1.4076774e-13, -5.5890568e-15, 8.9135105e-16, 1.9220049e-17, -3.1226127e-18, -2.7989666e-20, 4.6368363e-21),
    23: (0.0, 4.9366505e-05, 7.9379491e-06, -1.4343119e-06, -2.0060437e-07, 4.3102131e-08, 3.4605387e-09, -9.3263727e-10, -3.7283303e-11, 1.3092859e-11, 2.4405774e-13, -1.1755255e-13, -9.1931741e-16, 6.5486383e-16, 1.7211209e-18, -2.06733e-18, -1.0111723e-21, 2.830592e-21),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
