"""US9766433B2/embodiment-9: miniature camera lens, 7 elements, 4.66 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.66 / 1.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.055, 0.26, (1.544, 55.9)),  # 1
    (2.89, 0.072, None),
    (3.74, 0.745, (1.544, 55.9)),
    (-10.951, -0.005, None),
    (0.0, 0.055, None),  # 5: stop
    (2.196, 0.351, (1.639, 23.5)),
    (1.482, 0.474, None),
    (13.242, 1.291, (1.544, 55.9)),
    (-1.456, 0.05, None),
    (-1.435, 0.545, (1.639, 23.5)),  # 10
    (-1.856, 0.05, None),
    (-4.999, 0.4, (1.639, 23.5)),
    (-8.879, 0.922, None),
    (7.627, 0.4, (1.53, 55.8)),
    (1.762, 0.5, None),  # 15
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.402, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-11.705, 3.2982e-03, 1.1557e-02, -1.4484e-02, 5.943e-03, 4.9135e-03, -3.4688e-03, 5.5356e-04),
    2: (-20.0, -1.6039e-02, 1.2545e-02, -1.1491e-02, 1.8071e-02, 1.7784e-03, -4.3473e-03, 9.5771e-04),
    3: (0.22375, -4.7497e-02, 6.2982e-02, -6.1821e-02, 4.562e-02, -2.7134e-03, -8.9671e-03, 2.7975e-03),
    4: (-1.0, 4.5035e-02, -1.8793e-02, 5.5471e-03, -1.791e-02, 3.0907e-02, -2.1003e-02, 5.4203e-03),
    6: (1.3528, -1.1238e-01, 4.1436e-02, -7.0479e-02, 5.6089e-02, -3.0752e-02, 9.8645e-03, -1.8627e-03),
    7: (-1.6625, -9.9903e-02, 7.2799e-02, -5.6398e-02, 2.3849e-02, -3.1719e-03, -1.3939e-03, 4.2761e-04),
    8: (-1.0, -1.6102e-02, 5.3928e-03, -1.1821e-02, 1.4516e-02, -1.2458e-02, 5.7388e-03, -9.3927e-04),
    9: (-4.9104, -4.6491e-02, -2.4264e-02, 1.7606e-02, 4.6438e-03, -9.1623e-03, 3.5777e-03, -4.199e-04),
    10: (-1.1741, 1.6986e-01, -1.7177e-01, 1.2676e-01, -6.2592e-02, 1.8705e-02, -2.8008e-03, 1.3435e-04),
    11: (-1.1941, 1.0892e-01, -6.3928e-02, 3.3001e-02, -1.6464e-02, 4.401e-03, -4.7337e-04, 6.4622e-06),
    12: (-18.75, -1.8971e-02, 2.0994e-03, -1.2686e-03, 8.9254e-04, -1.0535e-03, 3.566e-04, -3.6026e-05),
    13: (2.1037, -4.8658e-02, 2.9408e-02, -1.6135e-02, 7.5006e-03, -1.863e-03, 2.2402e-04, -1.0474e-05),
    14: (-9.9792, -1.2393e-01, 2.6316e-02, -2.9623e-03, 5.9593e-04, -1.1805e-04, 1.1148e-05, -3.8634e-07),
    15: (-3.7549, -7.9116e-02, 2.5575e-02, -5.9009e-03, 8.7901e-04, -8.063e-05, 4.0481e-06, -8.3467e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
