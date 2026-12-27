"""US10935763B2/embodiment-1: miniature camera lens, 6 elements, 4.002 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.002 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.16, None),  # 1: stop
    (2.103, 0.422, (1.5449, 55.93)),
    (11.082, 0.04, None),
    (4.995, 0.25, (1.8081, 22.76)),
    (3.787, 0.361, None),  # 5
    (-4.088, 0.23, (1.6713, 19.24)),
    (-14.958, 0.057, None),
    (6.197, 0.513, (1.5352, 56.09)),
    (-10.418, 0.741, None),
    (-124.727, 0.539, (1.755, 52.32)),  # 10
    (-2.531, 0.87, None),
    (-1.611, 0.31, (1.5352, 56.09)),
    (6.684, 0.14, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.17929, 1.3099e-02, 9.9201e-03, -1.3792e-02, 1.722e-02, -3.5382e-03, -2.1e-03, 1.147e-03),
    3: (-179.51, 3.3344e-03, -7.1599e-03, 1.931e-02, 3.741e-03, -1.1352e-02, 1.6527e-02, -6.8587e-03),
    4: (-26.186, -3.1048e-02, -8.1356e-03, 6.5674e-03, 1.6064e-02, 5.2109e-03, -1.0762e-02, -7.7927e-04),
    5: (0.93732, -6.4047e-02, -1.7057e-02, -1.3505e-03, -1.0383e-02, 6.8327e-05, 1.3105e-02, -1.4049e-02),
    6: (7.8643, -2.8098e-02, -3.2609e-02, -3.5477e-02, 1.4053e-02, -1.5054e-02, -3.1913e-02, 3.0383e-02),
    7: (114.44, -3.8867e-02, 2.9828e-02, 1.519e-02, -2.0627e-02, 3.753e-03, -1.4163e-03, 2.045e-03),
    8: (-3.3457, -9.8652e-02, 5.4193e-02, -4.1661e-03, -2.9989e-03, -1.5439e-04, -1.6788e-04, 3.3718e-04),
    9: (-19.688, -6.5172e-02, -1.0211e-02, -1.5124e-04, 3.4897e-03, -2.5638e-04, 2.6616e-04, 2.3745e-04),
    10: (0.0, -1.077e-02, 2.8517e-03, -3.3271e-03, 3.0881e-04, 6.9965e-06, 5.3976e-06, -2.9346e-07),
    11: (-0.21949, 2.233e-02, 4.935e-03, -1.9495e-03, 2.7827e-04, -1.7456e-06, -3.2947e-07, -2.7908e-07),
    12: (-3.0409, -4.0261e-02, 8.1762e-03, 1.3152e-04, -6.5838e-05, -6.8082e-06, 1.2044e-06, -3.5561e-08),
    13: (3.4701, -3.0425e-02, 3.6931e-03, -3.197e-04, 7.6228e-06, -4.4009e-06, 8.1749e-07, -4.4218e-08),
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
