"""US9239451B2/example-3: camera lens, 30 elements, 8.5 mm, f/1.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 32
EPD = 8.5 / 1.76

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-35744.6283, 4.4, (1.8044, 39.59)),  # 1
    (335.2922, 1.8, None),
    (331.5461, 27.51, (1.43387, 95.2)),
    (-499.8278, 28.29, None),
    (341.013, 20.77, (1.43387, 95.2)),  # 5
    (-1391.3768, 0.1, None),
    (226.0039, 19.45, (1.43387, 95.2)),
    (1000.4569, 0.98, None),
    (196.446, 12.48, (1.43875, 94.93)),
    (357.6122, 1.74, None),  # 10
    (21939.9923, 1.8, (1.90366, 31.32)),
    (-3753.9746, 0.1, None),
    (-1425.4956, 1.8, (2.001, 29.13)),
    (51.3158, 5.61, None),
    (-188.8462, 1.75, (1.816, 46.62)),  # 15
    (48.4713, 8.98, (1.80809, 22.76)),
    (-69.5497, 1.25, None),
    (-49.4094, 4.31, (1.92286, 18.9)),
    (-31.5165, 1.75, (1.883, 40.76)),
    (83.3385, 6.01, None),  # 20
    (177.4843, 4.03, (1.43875, 94.93)),
    (-235.1618, 283.04, None),
    (-443.0062, 6.12, (1.497, 81.54)),
    (-115.7402, 4.4, None),
    (260.5767, 14.71, (1.56908, 71.3)),  # 25
    (-93.4413, 2.0, (1.84666, 23.78)),
    (-312.5029, 0.1, None),
    (198.4817, 12.82, (1.59522, 67.74)),
    (-159.694, 0.1, None),
    (254.182, 7.32, (1.43875, 94.93)),  # 30
    (-261.6537, 0.95, None),
    (0.0, 4.87, None),  # 32: stop
    (-96.0862, 1.8, (1.883, 40.76)),
    (113.1374, 0.01, None),
    (51.4332, 3.04, (1.48749, 70.23)),  # 35
    (81.459, 7.49, None),
    (110.3434, 1.8, (1.804, 46.58)),
    (41.8983, 11.12, (1.80518, 25.43)),
    (-52.9503, 1.8, (1.83481, 42.71)),
    (241.6775, 18.57, None),  # 40
    (205.3549, 1.8, (1.48749, 70.23)),
    (63.7577, 6.8, None),
    (157.4383, 5.03, (1.59522, 67.74)),
    (-65.0364, 1.61, None),
    (-44.3152, 1.8, (1.883, 40.76)),  # 45
    (141.9434, 1.61, None),
    (220.615, 5.6, (1.5725, 57.74)),
    (-54.1615, 2.7, None),
    (100.7099, 8.37, (1.618, 63.33)),
    (-39.4012, 1.8, (2.00069, 25.46)),  # 50
    (-53.3025, 6.7, None),
    (69.7009, 1.89, (1.883, 40.76)),
    (25.5162, 7.31, (1.51633, 64.14)),
    (-267.1571, 0.0, None),
    (0.0, 33.0, (1.60863, 46.6)),  # 55
    (0.0, 13.2, (1.51633, 64.14)),
    (0.0, 17.4, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    11: (-267624881.0, 2.3006715e-07, 1.0407436e-06, -2.7773495e-07, 3.8782708e-08, -2.9413945e-09, 1.3020247e-10, -3.1190884e-12, 3.1234166e-14),
    21: (36.690327, 1.3330602e-05, -3.193605e-06, 1.0943485e-06, -1.3038095e-07, 8.8433197e-09, -3.5553306e-10, 7.7954988e-12, -7.3468505e-14),
    31: (-71.132028, 4.1140128e-07, -2.7656413e-07, 9.1988855e-09, -4.1961159e-10, 2.7277986e-11, -8.4056994e-13, 1.2242426e-14, -6.9368806e-17),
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
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
