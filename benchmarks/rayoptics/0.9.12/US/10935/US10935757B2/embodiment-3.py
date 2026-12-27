"""US10935757B2/embodiment-3: miniature camera lens, 6 elements, 4.272 mm, f/2.18. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.272 / 2.18

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.22, None),  # 1: stop
    (1.937, 0.547, (1.545, 55.93)),
    (47.297, 0.035, None),
    (5.92, 0.253, (1.671, 19.243)),
    (3.097, 0.341, None),  # 5
    (-7.534, 0.23, (1.859, 22.729)),
    (-21.768, 0.107, None),
    (8.109, 0.489, (1.535, 56.093)),
    (19.574, 0.53, None),
    (49.717, 0.543, (1.773, 49.624)),  # 10
    (-2.996, 1.036, None),
    (-1.766, 0.26, (1.535, 56.093)),
    (7.56, 0.122, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.057623, -4.3507e-03, -3.9941e-04, -2.8563e-02, 1.665e-02, 3.127e-04, -1.1284e-02, 0.0),
    3: (0.0, -3.3938e-04, -3.4213e-02, -2.8613e-04, -3.2946e-03, 9.1516e-04, 4.6439e-04, -3.7377e-03),
    4: (7.5554, -4.3906e-03, -1.6725e-02, 1.178e-02, 4.2633e-03, 1.0977e-04, -9.7045e-04, -8.4021e-04),
    5: (1.4005, -1.1983e-02, -1.005e-02, 3.4346e-03, 3.4449e-03, -8.5152e-05, -7.8948e-04, -1.7945e-03),
    6: (-20.601, -1.2368e-02, -2.3352e-02, 6.3715e-04, 1.3581e-03, -1.2729e-04, 1.3259e-03, 1.4871e-03),
    7: (180.0, -1.7235e-02, 2.2104e-02, 3.8852e-03, 2.9762e-04, 5.654e-04, 2.4071e-04, 4.2782e-04),
    8: (-150.0, -1.0233e-01, 4.5143e-02, -1.9705e-03, -1.5888e-03, 1.1653e-03, -4.3703e-06, -3.0941e-04),
    9: (-200.0, -1.071e-01, 1.6906e-02, -8.7079e-03, 3.5799e-03, -5.7808e-04, 7.5087e-06, 1.3094e-04),
    10: (0.0, -1.0101e-02, -1.3445e-03, -1.754e-03, 3.2498e-04, -2.2291e-05, 1.5008e-06, 5.9948e-07),
    11: (-0.28762, 2.524e-02, 2.1627e-03, -1.5991e-03, 1.7373e-04, 2.2324e-05, -5.4097e-06, 2.0427e-07),
    12: (-3.5532, -3.5266e-02, 6.3378e-03, 3.5651e-04, -1.0152e-04, -2.1479e-06, 9.7908e-07, -3.5107e-08),
    13: (4.6981, -3.0443e-02, 3.4356e-03, -2.8782e-04, 1.1503e-06, 1.2957e-07, 0.0, 0.0),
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
