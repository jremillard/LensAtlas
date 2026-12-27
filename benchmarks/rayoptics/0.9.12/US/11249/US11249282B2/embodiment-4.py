"""US11249282B2/embodiment-4: miniature camera lens, 7 elements, 3.94 mm, f/1.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.94 / 1.53

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.541, None),  # 1: stop
    (1.729, 0.802, (1.545, 56.1)),
    (5.209, 0.082, None),
    (3.424, 0.22, (1.669, 19.4)),
    (2.752, 0.196, None),  # 5
    (0.0, 0.117, None),
    (9.539, 0.472, (1.545, 56)),
    (-10.023, 0.121, None),
    (-2.563, 0.27, (1.669, 19.4)),
    (-6.397, 0.07, None),  # 10
    (4.122, 0.32, (1.632, 23.3)),
    (2.826, 0.16, None),
    (2.454, 0.553, (1.58, 34.8)),
    (-2.148, 0.286, None),
    (-2.55, 0.37, (1.564, 38.2)),  # 15
    (2.142, 0.373, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.347, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.871, 2.1996e-02, -7.7219e-03, 3.8856e-02, -5.2635e-02, 3.4238e-02, -9.0151e-03, 0.0),
    3: (-66.851, -7.7232e-02, 1.2235e-01, -1.1136e-01, 5.6732e-02, -1.8097e-02, 2.2931e-03, 0.0),
    4: (0.0, -2.3122e-01, 2.7109e-01, -1.8792e-01, 7.0647e-02, -6.8454e-03, -2.2865e-04, 0.0),
    5: (-3.4632, -1.2219e-01, 1.7497e-01, -1.9527e-01, 2.351e-01, -1.9368e-01, 7.2698e-02, 0.0),
    7: (40.787, -7.1481e-02, -1.5172e-02, -5.7329e-02, 7.0757e-02, -9.5949e-02, 4.652e-02, 0.0),
    8: (0.0, 1.0027e-02, -3.4123e-01, 6.205e-01, -8.5678e-01, 5.9953e-01, -1.5604e-01, 0.0),
    9: (1.5189, 1.6659e-01, -6.3403e-01, 1.0673e+00, -1.1061e+00, 6.2946e-01, -1.4543e-01, 0.0),
    10: (0.0, 9.6017e-02, -3.0157e-01, 2.4977e-01, -2.9463e-02, -6.7432e-02, 2.5303e-02, 0.0),
    11: (2.0421, -2.6157e-01, 5.3179e-01, -8.821e-01, 7.7928e-01, -3.5928e-01, 7.1674e-02, -3.1657e-03),
    12: (-28.396, -3.633e-01, 5.9283e-01, -7.2717e-01, 5.0654e-01, -1.9132e-01, 3.6933e-02, -2.8571e-03),
    13: (0.0, -2.0488e-01, 1.9461e-01, -1.803e-01, 7.0152e-02, -1.1812e-02, 9.1284e-04, -4.537e-05),
    14: (-18.441, 2.6977e-02, 2.4703e-02, -5.1266e-02, 2.097e-02, -2.8727e-03, -2.8944e-05, 2.507e-05),
    15: (0.0, -5.7553e-02, -4.1038e-02, 6.5651e-02, -2.6774e-02, 5.2839e-03, -5.2538e-04, 2.1294e-05),
    16: (-13.755, -1.0285e-01, 5.0161e-02, -1.8309e-02, 4.4346e-03, -6.7443e-04, 5.6997e-05, -1.9916e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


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
