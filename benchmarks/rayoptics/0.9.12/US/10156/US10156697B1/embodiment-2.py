"""US10156697B1/embodiment-2: miniature camera lens, 7 elements, 3.876 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.876 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (49.803, 0.2, (1.8548, 24.8)),
    (19.365, 0.102, None),
    (3.253, 0.501, (1.5445, 55.99)),
    (-10.645, 0.03, None),  # 5
    (4.821, 0.2, (1.6713, 19.24)),
    (3.962, 0.404, None),
    (16.838, 0.437, (1.6713, 19.24)),
    (5.527, 0.321, None),
    (-13.674, 1.049, (1.5352, 56.12)),  # 10
    (-1.182, 0.02, None),
    (16.249, 0.571, (1.5388, 56.09)),
    (3.606, 0.25, None),
    (7.588, 0.526, (1.755, 51.16)),
    (2.08, 0.8, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.348, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (2911.2, -7.8189e-03, -1.5287e-02, 1.1944e-02, 1.6161e-02, -3.1024e-03, -1.7163e-02, 0.0),
    3: (276.82, -2.2428e-03, 6.1344e-03, 9.5311e-03, 2.1874e-02, 2.0629e-02, -3.8488e-02, 0.0),
    4: (-2.7916, -2.0613e-03, 3.3215e-03, 6.6338e-03, 8.6706e-03, 5.9858e-03, -9.1633e-03, 0.0),
    5: (80.254, -6.8893e-02, 8.9602e-03, -7.3733e-03, 2.1006e-03, 4.4339e-04, -6.4561e-03, 5.5354e-03),
    6: (0.0, -4.6685e-03, -2.9112e-03, 3.1466e-03, -9.9088e-03, -5.0003e-03, -1.9952e-03, -9.9544e-04),
    7: (0.0, -3.1369e-03, 9.658e-03, -1.7494e-03, -3.2021e-03, -4.3777e-03, -3.5526e-04, 1.484e-04),
    8: (-283.28, -1.1308e-01, -1.3673e-02, -7.102e-03, 1.1655e-02, 7.7875e-03, 4.942e-04, -2.8661e-03),
    9: (8.7612, -7.6521e-02, -5.6029e-03, -6.7019e-04, -9.7975e-04, 3.2539e-04, 0.0, 0.0),
    10: (71.753, -6.7624e-03, 1.5365e-02, -8.8257e-03, -1.8139e-04, 3.5164e-04, 0.0, 0.0),
    11: (-2.6695, -6.6447e-02, 2.1129e-02, -2.0375e-03, 5.6631e-04, 0.0, 0.0, 0.0),
    12: (-166.0, -2.0178e-02, 1.7767e-03, -3.94e-05, -1.0159e-04, 0.0, 0.0, 0.0),
    13: (-2.0524, -3.1965e-03, -1.2845e-04, -4.92e-06, 9.9279e-07, 0.0, 0.0, 0.0),
    14: (0.88624, 4.2641e-04, -2.1179e-04, -7.6817e-06, 2.2915e-06, 0.0, 0.0, 0.0),
    15: (-7.9006, -1.0993e-02, 1.9299e-03, -2.2023e-04, 7.147e-06, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
