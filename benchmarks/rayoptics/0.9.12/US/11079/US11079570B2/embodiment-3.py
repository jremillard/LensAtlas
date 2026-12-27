"""US11079570B2/embodiment-3: miniature camera lens, 6 elements, 5.94 mm, f/1.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 10000.0
STOP = 1
EPD = 5.94 / 1.34

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.8, None),  # 1: stop
    (2.702, 1.947, (1.531, 56)),
    (6.594, 0.275, None),
    (2.728, 0.592, (1.62, 20.4)),
    (2.548, 0.514, None),  # 5
    (0.0, 0.187, None),
    (8.247, 0.464, (1.531, 56)),
    (10.036, 0.443, None),
    (8.954, 0.411, (1.531, 56)),
    (-6.907, 0.058, None),  # 10
    (21.441, 0.403, (1.498, 56.8)),
    (2.396, 0.273, None),
    (2.516, 0.4, (1.531, 56)),
    (2.235, 0.5, None),
    (0.0, 0.21, (1.501, 64.2)),  # 15
    (0.0, 0.304, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.4243, 2.4938e-02, -3.9585e-03, 5.5701e-04, -1.0552e-05, -2.2308e-05, 4.0809e-06, -3.2654e-07),
    3: (4.6984, -2.5223e-02, 2.9089e-03, -1.4257e-03, 3.277e-04, -3.0176e-05, -2.8309e-07, 1.1134e-07),
    4: (-1.7305, -1.619e-02, -2.1271e-03, 1.8608e-03, -1.9667e-03, 1.0048e-03, -2.0032e-04, 1.5417e-05),
    5: (-9.223, 6.5036e-02, -5.6776e-02, 5.9417e-02, -5.1071e-02, 2.7713e-02, -8.1227e-03, 1.0019e-03),
    7: (4.7889, -2.6556e-02, -1.3605e-02, 2.4785e-02, -2.8162e-02, 1.6707e-02, -5.3938e-03, 6.9775e-04),
    8: (-42.497, -3.3342e-02, -1.562e-02, 2.8974e-02, -2.9225e-02, 1.5147e-02, -4.1001e-03, 4.5388e-04),
    9: (-20.552, -4.4687e-02, 5.7202e-02, -4.4798e-02, 1.5418e-02, -3.6875e-03, 4.8399e-04, -1.3086e-05),
    10: (-15.53, 6.4169e-03, 6.0953e-02, -4.8753e-02, 1.5632e-02, -2.6207e-03, 2.3414e-04, -9.0264e-06),
    11: (-7.3319, 1.3421e-02, -3.0623e-02, 1.3134e-02, -2.6451e-03, 2.8134e-04, -1.4995e-05, 3.0803e-07),
    12: (-0.47687, -5.3808e-02, 5.5983e-04, 3.311e-03, -1.3074e-03, 2.312e-04, -2.0897e-05, 7.8668e-07),
    13: (-17.435, -5.3745e-02, 2.1805e-02, -4.3855e-03, 3.7292e-04, -5.503e-06, -4.9583e-07, 0.0),
    14: (-10.892, -6.701e-02, 2.3543e-02, -7.3939e-03, 1.631e-03, -2.1269e-04, 1.4948e-05, -4.3748e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
