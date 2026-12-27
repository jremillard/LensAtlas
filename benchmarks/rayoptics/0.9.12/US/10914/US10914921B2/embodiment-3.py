"""US10914921B2/embodiment-3: miniature camera lens, 6 elements, 4.149 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.149 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.16, None),  # 1: stop
    (2.031, 0.503, (1.5449, 55.93)),
    (80.665, 0.037, None),
    (5.582, 0.23, (1.6713, 19.24)),
    (3.188, 0.363, None),  # 5
    (-6.971, 0.229, (1.6713, 19.24)),
    (-17.921, 0.134, None),
    (16.689, 0.562, (1.5352, 56.09)),
    (35.136, 0.491, None),
    (5.909, 0.711, (1.5352, 56.09)),  # 10
    (-1.917, 0.777, None),
    (-1.971, 0.328, (1.804, 46.58)),
    (7.576, 0.126, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.010959, -3.7039e-03, 5.5834e-03, -2.7709e-02, 9.1911e-03, 6.6053e-03, -1.1645e-02, -2.8609e-05),
    3: (-100.0, 7.8039e-03, -3.4116e-02, 1.2873e-03, 2.6434e-03, -3.4823e-04, -6.6641e-03, 1.5042e-03),
    4: (0.45147, -8.9223e-03, -2.0204e-02, 1.0163e-02, 8.305e-03, -1.0489e-03, -1.144e-03, 8.9696e-04),
    5: (-0.58074, -3.0456e-02, -8.6703e-03, -1.0463e-02, -3.3967e-03, 1.408e-03, 2.302e-03, -5.0767e-03),
    6: (13.441, -1.8807e-02, -2.5967e-02, -1.1407e-02, -5.9004e-03, -4.9103e-03, -1.6747e-03, 1.3521e-03),
    7: (55.424, -9.7156e-03, 1.4626e-02, 7.9262e-03, 5.2764e-04, 1.2175e-04, -6.9557e-05, 1.1362e-07),
    8: (-134.67, -9.705e-02, 3.9436e-02, -2.3834e-03, 4.4867e-05, 1.22e-03, -9.1556e-05, -3.0864e-04),
    9: (0.0, -1.0778e-01, 1.0524e-02, -4.1208e-03, 1.2507e-03, -6.9794e-04, 2.4273e-05, 1.8234e-04),
    10: (-21.079, -2.4932e-02, 4.8207e-03, -3.1934e-03, 1.8418e-04, -1.385e-05, 4.8673e-06, 1.0693e-06),
    11: (-0.48003, 4.9066e-02, 2.2893e-03, -1.7362e-03, 2.1161e-04, 2.3158e-05, -6.5355e-06, 3.9083e-07),
    12: (-5.5071, -3.6883e-02, 6.7403e-03, 1.3351e-04, -6.1482e-05, -4.4109e-06, 8.1518e-07, -2.0833e-08),
    13: (4.3984, -3.3089e-02, 3.7666e-03, -2.7505e-04, 2.774e-06, -3.9197e-06, 8.4996e-07, -4.5951e-08),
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
