"""US12287457B2/example-13: camera lens, 12 elements, 48.912 mm, f/1.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 48.912 / 1.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-147.83201, 2.4, (1.56607, 42.61)),  # 1
    (86.55844, 13.196, None),
    (-1112.59959, 10.0, (1.497, 81.61)),
    (-74.96995, 1.01, None),
    (56.10284, 7.35, (1.92286, 20.88)),  # 5
    (168.76278, 0.2, None),
    (39.9994, 10.364, (1.497, 81.61)),
    (153.92109, 0.2, None),
    (33.63361, 9.003, (1.5835, 61.79)),
    (143.73093, 1.5, (1.89286, 20.36)),  # 10
    (32.94, 2.35, None),
    (58.54173, 1.5, (1.98613, 16.48)),
    (26.84925, 7.0, None),
    (0.0, 11.0, None),  # 14: stop
    (-16.34007, 2.374, (1.68948, 31.02)),  # 15
    (-20.92321, 0.2, None),
    (46.16889, 5.601, (2.001, 29.13)),
    (-34.75772, 1.11, (1.82933, 23.53)),
    (36.00359, 1.259, None),
    (65.48463, 7.692, (2.001, 29.13)),  # 20
    (-21.60337, 1.21, (1.72399, 28.8)),
    (-221.70851, 15.398, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    15: (0.0, 1.164292e-05, 2.1306014e-05, -3.3814546e-06, -1.9812243e-07, 1.0663262e-07, -1.5803952e-09, -1.8092896e-09, 9.0694353e-11, 1.818597e-11, -1.4218748e-12, -9.8519189e-14, 1.1294372e-14, 1.8703189e-16, -4.5775183e-17, 5.1939904e-19, 7.4994186e-20, -2.1146255e-21),
    16: (0.0, 1.4474213e-05, 2.0258437e-05, -4.040008e-06, 4.7913832e-08, 9.6017868e-08, -8.4598138e-09, -9.9449719e-10, 1.5710711e-10, 4.0001956e-12, -1.4517868e-12, 1.3061204e-14, 7.4850181e-15, -2.013674e-16, -2.0557864e-17, 7.6973691e-19, 2.3482464e-20, -1.0301864e-21),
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
