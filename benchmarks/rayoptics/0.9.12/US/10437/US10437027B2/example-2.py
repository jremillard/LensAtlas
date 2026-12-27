"""US10437027B2/example-2: wide-angle lens, 19 elements, -1 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27
EPD = -1 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-28.4161, 0.5914, (1.58313, 59.46)),  # 1
    (3.1877, 1.9307, None),
    (9.5077, 0.4223, (1.804, 46.58)),
    (2.1215, 1.484, None),
    (-3.176, 1.6897, (1.60311, 60.64)),  # 5
    (-4.3955, 0.0051, None),
    (5.0478, 0.5524, (1.83481, 42.72)),
    (44.621, 0.9073, None),
    (-2.8724, 1.2679, (1.8, 29.84)),
    (-3.5729, 2.0894, None),  # 10
    (9.8123, 1.5594, (1.59282, 68.62)),
    (-3.1684, 0.2067, (1.71736, 29.52)),
    (-6.01, 0.9589, None),
    (5.5703, 1.6775, (1.497, 81.61)),
    (-3.6845, 0.199, (1.80518, 25.46)),  # 15
    (8.6544, 2.2997, None),
    (6.9267, 1.1768, (1.58313, 59.46)),
    (-5.201, 3.6773, None),
    (4.4395, 1.0397, (1.84666, 23.78)),
    (10.9265, 2.3957, None),  # 20
    (-4.61, 1.0138, (1.51742, 52.43)),
    (6.4147, 0.6609, None),
    (-99.7684, 0.8315, (1.8, 29.84)),
    (-6.1678, 2.3912, None),
    (5.6136, 1.0559, (1.59282, 68.62)),  # 25
    (-17.121, 3.54, None),
    (0.0, 0.4475, None),  # 27: stop
    (2.6166, 0.1477, (1.51742, 52.43)),
    (2.2266, 0.8724, None),
    (-2.1642, 0.1433, (1.84666, 23.78)),  # 30
    (10.5923, 0.7858, (1.59282, 68.62)),
    (-3.4882, 0.0049, None),
    (48.6216, 0.8672, (1.59282, 68.62)),
    (-3.7327, 2.4441, None),
    (10.5646, 0.9083, (1.89286, 20.36)),  # 35
    (-17.5673, 3.0415, None),
    (0.0, 4.2243, (1.51633, 64.14)),
    (0.0, 0.0029, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (-1.00000762985, 1.91408828e-02, 7.79071137e-04, -9.89629774e-04, 1.08015681e-04, 1.63122617e-05, -2.93147023e-06, 2.6603125e-08, 3.80339069e-08, -4.11032685e-09, -3.02625387e-10, 1.33747722e-11, -3.90030584e-12, 1.54060542e-12, 4.04930765e-13),
    2: (-2.59640105, 3.78525744e-02, -2.63303267e-02, 3.31670557e-02, -2.57447646e-02, 1.41563539e-02, -5.55663212e-03, 1.56846843e-03, -3.25360687e-04, 4.96325958e-05, -5.34511402e-06, 4.2257195e-07, -2.06020966e-08, 2.09403135e-10, -4.16926444e-10),
    17: (-0.527232371, -4.91751518e-03, 1.05764524e-02, -6.54558089e-03, 3.64498152e-03, -4.01192533e-03, 2.62506077e-03, -8.30106731e-04, 6.87459767e-05, 1.77334354e-05, 5.18467948e-06, -5.38536547e-06, 1.25242824e-06, -1.10682377e-07, 2.23983419e-09),
    18: (-14.4228925, -1.11356946e-02, 1.61799985e-02, -3.04716398e-03, -2.31918247e-03, 1.26375715e-03, -3.95728833e-04, 1.2506379e-04, -2.49054453e-05, 4.56941844e-07, 6.99499362e-08, 2.54779603e-07, -7.88546454e-08, 9.04308229e-09, -6.33101039e-10),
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
