"""US12276777B2/embodiment-6: miniature camera lens, 7 elements, 1.87 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.87 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.382, 0.509, (1.804, 46.5)),  # 1
    (2.412, 1.648, None),
    (5.133, 0.586, (1.544, 56)),
    (1.573, 0.708, None),
    (3.653, 1.521, (1.904, 31.3)),  # 5
    (-9.153, 0.507, None),
    (0.0, 0.273, None),  # 7: stop
    (23.346, 0.99, (1.544, 56)),
    (-1.742, 0.071, None),
    (-8.288, 0.452, (1.671, 19.2)),  # 10
    (2.045, 0.207, None),
    (14.787, 1.413, (1.544, 56)),
    (-4.453, 0.536, None),
    (2.215, 1.434, (1.544, 56)),
    (5.571, 0.429, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.932, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.05, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-12.531, -5.3831e-03, 3.6441e-04, -4.228e-05, -5.4258e-05, 3.8618e-06, 2.1416e-06, -2.5238e-07),
    4: (-0.8492, -1.6565e-02, 2.8008e-03, -1.4996e-03, 2.9558e-04, -1.5332e-04, 7.3217e-05, -9.7137e-06),
    8: (30.847, 1.2834e-02, -5.3486e-03, -5.8404e-03, 6.2947e-03, -7.4458e-03, 4.5931e-03, -3.2309e-03),
    9: (-9.2294, -5.6633e-02, 4.4697e-03, 3.5393e-02, -4.4525e-02, 4.6027e-03, 7.5659e-03, -2.4811e-03),
    10: (-6.5156, -9.7458e-02, 8.3717e-03, 3.2731e-02, -3.3268e-02, 5.9816e-03, -2.2693e-03, 1.4229e-03),
    11: (-12.353, -3.7678e-02, 1.8774e-02, -4.3228e-03, -6.3621e-05, 1.5468e-04, 1.356e-05, -7.5174e-06),
    12: (12.204, 1.4242e-02, -1.777e-02, 7.7017e-03, -1.3423e-03, 5.0034e-05, 1.7355e-05, -2.0892e-06),
    13: (2.3998, -5.709e-02, 2.4785e-02, -6.3681e-03, 7.7669e-04, -7.8708e-06, -3.629e-06, 1.1174e-06),
    14: (-5.6703, -1.4583e-02, 2.507e-03, -1.3996e-04, 5.1529e-06, -2.3571e-07, -2.0582e-08, 9.6054e-10),
    15: (-10.467, -1.6373e-02, 8.2056e-04, 2.3741e-04, -2.2449e-05, -2.6735e-07, 2.4476e-08, 1.4301e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
