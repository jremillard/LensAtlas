"""US9989741B1/embodiment-5: camera lens, 5 elements, 10.68 mm, f/2.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 10.68 / 2.81

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.419, None),  # 1: stop
    (3.982, 1.991, (1.545, 56.1)),
    (-7.313, 0.178, None),
    (-3.802, 1.914, (1.639, 23.3)),
    (-11.657, 0.05, None),  # 5
    (15.02, 0.445, (1.544, 56)),
    (21.022, 0.05, None),
    (3.072, 0.729, (1.614, 26)),
    (2.798, 0.353, None),
    (0.0, 0.506, None),  # 10
    (-15.846, 0.453, (1.544, 56)),
    (14.574, 1.2, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 3.009, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.16306, -2.8449e-03, 9.3771e-04, -1.2018e-03, 5.9818e-04, -1.6594e-04, 2.2056e-05, -1.0417e-06),
    3: (-6.5048, 8.4413e-03, 5.9927e-03, -1.5029e-02, 1.3054e-02, -6.1286e-03, 1.4452e-03, -1.3273e-04),
    4: (-0.6018, 3.0556e-02, -8.8341e-04, -1.1851e-02, 1.2065e-02, -6.0838e-03, 1.5131e-03, -1.4556e-04),
    5: (8.7117, 2.1891e-02, -2.2684e-02, 2.3768e-02, -1.2916e-02, 2.7325e-03, 1.5054e-05, -4.7047e-05),
    6: (67.506, 1.7188e-03, -3.1438e-02, 5.5686e-02, -4.1674e-02, 1.5667e-02, -2.9405e-03, 2.3015e-04),
    7: (20.606, -1.8644e-02, -3.1776e-03, 3.3492e-02, -4.8637e-02, 3.0723e-02, -8.9863e-03, 1.0013e-03),
    8: (-3.0486, -8.9955e-03, 1.9886e-03, 1.3768e-02, -3.3363e-02, 2.3668e-02, -6.7585e-03, 6.575e-04),
    9: (-2.7097, -1.8292e-02, 2.1453e-02, -2.7654e-02, 2.1517e-02, -1.3864e-02, 6.288e-03, -1.1314e-03),
    11: (67.06, -1.0171e-01, 1.8107e-03, 2.8457e-02, -3.1515e-02, 1.3982e-02, -2.1339e-03, 2.5833e-05),
    12: (-30.962, -8.0471e-02, 1.7947e-02, 3.6181e-03, -7.9403e-03, 4.237e-03, -1.0011e-03, 8.8257e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 11}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
