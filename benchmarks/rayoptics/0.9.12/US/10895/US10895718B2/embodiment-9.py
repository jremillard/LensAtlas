"""US10895718B2/embodiment-9: wide-angle lens, 7 elements, 4.35 mm, f/1.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.35 / 1.94

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-4.802, 0.292, (1.562, 44.6)),  # 1
    (-3.122, 0.377, None),
    (0.0, -0.342, None),  # 3: stop
    (2.07, 0.375, (1.544, 56)),
    (1.921, 0.377, None),  # 5
    (8.879, 0.865, (1.544, 56)),
    (-3.035, -0.288, None),
    (0.0, 0.434, None),
    (-24.535, 0.305, (1.669, 19.4)),
    (8.651, 0.573, None),  # 10
    (-4.661, 0.368, (1.614, 26)),
    (-8.569, 0.088, None),
    (-3.652, 1.003, (1.544, 56)),
    (-1.012, 0.189, None),
    (7.61, 0.608, (1.534, 55.9)),  # 15
    (1.035, 1.0, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.335, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-28.428, 2.1284e-02, 2.6941e-03, 3.6419e-03, -2.3325e-03, 6.2734e-04, -7.455e-05, 0.0, 0.0, 0.0),
    2: (-38.542, 4.3833e-03, 4.3196e-02, -2.6257e-02, 1.303e-02, -3.4071e-03, 3.8323e-04, 0.0, 0.0, 0.0),
    4: (1.0959, 2.242e-03, -7.8742e-02, 1.3306e-01, -1.2312e-01, 6.114e-02, -1.3206e-02, 0.0, 0.0, 0.0),
    5: (-3.5198, -5.7202e-02, 1.0655e-01, -8.8076e-02, 4.1012e-02, -9.7254e-04, -2.8204e-03, 0.0, 0.0, 0.0),
    6: (-44.629, -1.0316e-02, 3.9687e-03, -3.3996e-02, 4.0963e-02, -3.2192e-02, 9.518e-03, 0.0, 0.0, 0.0),
    7: (-6.7679, -1.0704e-01, 6.7216e-02, -3.8568e-02, -3.0867e-02, 5.4364e-02, -2.8912e-02, 5.487e-03, 0.0, 0.0),
    9: (68.16, -1.4784e-01, 1.3998e-01, -1.361e-01, 7.7263e-02, -2.8848e-02, 8.6756e-03, -1.4752e-03, 0.0, 0.0),
    10: (-39.053, -8.5963e-02, 7.9332e-02, -6.402e-02, 3.0781e-02, -9.5187e-03, 1.9067e-03, -1.7676e-04, 0.0, 0.0),
    11: (3.3546, -6.4109e-02, 2.561e-02, -4.914e-02, 6.0449e-02, -4.1828e-02, 1.6126e-02, -3.1032e-03, 2.3079e-04, 0.0),
    12: (13.448, -2.8116e-02, -3.1421e-02, 1.1968e-02, 2.0882e-03, -2.8308e-03, 8.5962e-04, -8.5098e-05, 0.0, 0.0),
    13: (-0.17605, -1.6813e-03, -2.5214e-02, -6.9923e-03, 2.2057e-02, -1.1511e-02, 2.7347e-03, -3.1355e-04, 1.4025e-05, 0.0),
    14: (-3.6529, -1.1008e-01, 7.1985e-02, -4.5754e-02, 2.041e-02, -5.0062e-03, 6.6096e-04, -4.4107e-05, 1.152e-06, 0.0),
    15: (-20.643, -4.0293e-02, 8.6366e-03, -1.5818e-03, 2.1842e-04, -1.677e-05, 4.5112e-07, 2.0183e-08, -1.6059e-09, 2.9435e-11),
    16: (-5.0065, -2.4501e-02, 5.4277e-03, -9.5581e-04, 1.1289e-04, -8.4511e-06, 3.443e-07, -3.7343e-09, -2.0656e-10, 5.5897e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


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
