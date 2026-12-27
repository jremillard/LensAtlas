"""US9323033B2/example-1: camera lens, 19 elements, 1 mm, f/1.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1 / 1.66

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (62.5575, 0.52, (1.80518, 25.42)),  # 1
    (14.3128, 2.37, (1.497, 81.54)),
    (-59.427, 0.02, None),
    (24.2322, 1.08, (1.497, 81.54)),
    (734.3554, 0.02, None),  # 5
    (9.9476, 1.11, (1.804, 46.58)),
    (25.6487, 0.21, None),
    (13.7361, 0.19, (1.883, 40.76)),
    (1.868, 1.04, None),
    (-6.7792, 0.17, (1.883, 40.76)),  # 10
    (7.0903, 0.02, None),
    (3.8928, 1.02, (1.84661, 23.78)),
    (-4.6854, 0.18, (1.83481, 42.73)),
    (49.3245, 10.14, None),
    (0.0, 0.47, None),  # 15: stop
    (24.793, 0.84, (1.58313, 59.46)),
    (-5.6525, 0.2, None),
    (-3.8406, 0.2, (1.84501, 43.5)),
    (3.4552, 1.22, (1.7821, 25.89)),
    (-8.2959, 0.79, None),  # 20
    (6.8295, 0.21, (1.84501, 23.34)),
    (4.1092, 1.22, (1.48749, 57.35)),
    (-10.5181, 0.35, None),
    (-8.3564, 0.38, (1.84501, 43.5)),
    (-48.8576, 2.2, None),  # 25
    (10.2132, 1.2, (1.54797, 63.16)),
    (-4.3028, 0.22, (1.84501, 22.75)),
    (-10.8826, 0.12, None),
    (9.2468, 1.2, (1.58313, 59.46)),
    (-5.8227, 0.35, None),  # 30
    (-6.142, 0.23, (1.84293, 43.71)),
    (6.0096, 1.29, (1.64684, 39.15)),
    (-4.782, 2.39, None),
    (0.0, 4.92, (1.70155, 41.1)),
    (0.0, 1.58, (1.51632, 64)),  # 35
    (0.0, 0.02, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    16: (-15.830907, 3.2274563e-07, 3.5241094e-03, -4.3684296e-04, -1.1177234e-04, 2.1091717e-04, -2.3834841e-04, 1.5429027e-04, -3.6189639e-05, 2.9826322e-06, -3.6242351e-05, 4.9841153e-05, -2.8970549e-05, 8.2118484e-06, -9.3787084e-07),
    17: (-7.7784973, 1.6594979e-06, -5.391658e-03, 1.5825505e-03, -2.6095717e-03, 1.9344589e-03, -1.2950272e-03, 1.275072e-03, -6.824172e-04, -1.3949296e-04, 3.5078613e-04, -1.8288619e-04, 4.6889139e-05, -5.7025755e-06, 1.8275573e-07),
    29: (-4.965267, -7.7009294e-07, -3.5335231e-04, 1.5281233e-03, -1.1570932e-03, 2.9876758e-05, 3.3673581e-04, -9.4220684e-05, -4.9077647e-05, 2.134003e-05, 1.0727559e-05, -1.0933248e-05, 3.9933072e-06, -7.4014088e-07, 5.7397779e-08),
    30: (-2.512213, -5.3665512e-07, 6.2838405e-04, -1.6663875e-04, 6.1665658e-05, -8.9456155e-05, 9.0253621e-05, -5.5210801e-05, 1.6765088e-05, 2.564816e-06, -5.0947242e-06, 2.4337996e-06, -6.2553309e-07, 8.7973798e-08, -5.3506279e-09),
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
