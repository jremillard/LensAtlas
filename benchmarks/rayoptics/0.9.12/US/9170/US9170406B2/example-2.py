"""US9170406B2/example-2: wide-angle lens, 27 elements, 10.35 mm, f/2.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 32
EPD = 10.35 / 2.66

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (470.9983, 4.0, (1.8, 48)),  # 1
    (41.0589, 16.094, None),
    (62.9792, 3.0, (1.776, 50.4)),
    (31.0924, 20.179, None),
    (-73.6227, 1.252, (1.84458, 36.04)),  # 5
    (82.0299, 4.685, (1.88, 21)),
    (143.1938, 2.274, None),
    (763.0652, 11.508, (1.71089, 55.96)),
    (140.4752, 0.798, None),
    (132.9438, 13.678, (1.84275, 43.73)),  # 10
    (-72.795, 1.0, None),
    (253.891, 13.179, (1.435, 67.21)),
    (-53.1753, 0.15, None),
    (-52.8532, 1.2, (1.88, 32.17)),
    (-116.7888, 0.15, None),  # 15
    (118.3431, 6.071, (1.88, 40)),
    (56.2979, 11.362, (1.53101, 52.25)),
    (-648.8113, 9.61, None),
    (-171.1832, 7.742, (1.44404, 88.61)),
    (-57.1931, 0.15, None),  # 20
    (210.5396, 6.067, (1.46646, 85.16)),
    (-150.097, 1.5, None),
    (54.3153, 1.2, (1.59383, 65.57)),
    (28.1405, 5.854, None),
    (-207.0111, 1.2, (1.75207, 52.79)),  # 25
    (48.3708, 12.41, None),
    (83.8563, 2.824, (1.88, 38.77)),
    (-562.6506, 29.51, None),
    (-40.7044, 1.2, (1.54852, 62.82)),
    (72.9617, 3.402, (1.88, 40)),  # 30
    (-158.1955, 22.12, None),
    (0.0, 0.15, None),  # 32: stop
    (239.6311, 2.535, (1.48512, 82.29)),
    (-129.7054, 0.401, None),
    (97.7861, 2.06, (1.7223, 28.89)),  # 35
    (407.6609, 16.026, None),
    (111.6274, 4.896, (1.50065, 79.9)),
    (-28.9338, 1.2, (1.66944, 48.47)),
    (-148.9545, 17.316, None),
    (55.8637, 4.799, (1.57443, 68.55)),  # 40
    (-43.233, 0.15, None),
    (44.2412, 6.159, (1.59816, 64.85)),
    (-24.1805, 1.2, (1.88, 40)),
    (22.879, 1.526, None),
    (43.065, 7.48, (1.48644, 57.54)),  # 45
    (-16.275, 1.2, (1.88, 40)),
    (655.6435, 2.71, None),
    (177.0823, 8.628, (1.56751, 69.61)),
    (-22.1327, 0.0, None),
    (0.0, 3.7, (1.51633, 64.14)),  # 50
    (0.0, 29.51, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 4.296267e-06, -2.221908e-09, 1.1780648e-12, -3.4984459e-16, 5.2002804e-20),
    3: (0.0, -4.0589178e-06, -4.4212017e-10, 1.9297163e-12, -1.0397768e-15, 1.9212938e-19),
    23: (0.0, 1.4059522e-06, 1.6091609e-09, -4.6706923e-12, 1.0485605e-14, -7.9038595e-18),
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
