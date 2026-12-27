"""US10502931B2/embodiment-9: miniature camera lens, 7 elements, 5.03 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.03 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.055, 0.19, (1.639, 23.2)),  # 1
    (8.763, 0.1, None),
    (2.623, 0.356, (1.544, 55.9)),
    (2.777, 0.164, None),
    (0.0, 0.1, None),  # 5: stop
    (1.981, 0.909, (1.544, 55.9)),
    (8.366, 0.05, None),
    (3.474, 0.261, (1.671, 19.5)),
    (3.071, 0.808, None),
    (5.386, 0.225, (1.511, 56.8)),  # 10
    (3.981, 0.437, None),
    (6.024, 1.115, (1.544, 55.9)),
    (-4.612, 0.604, None),
    (-1.624, 0.245, (1.534, 55.9)),
    (-35.714, 0.4, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.225, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-34.934, 8.1544e-03, -1.8116e-02, 9.8382e-03, -1.7835e-03, 9.9399e-05, 0.0, 0.0),
    2: (-42.37, 2.9446e-02, -3.138e-02, 1.3095e-02, -1.5525e-03, 0.0, 0.0, 0.0),
    3: (-0.050519, -3.2411e-02, 1.1916e-02, -9.9394e-03, 1.4148e-03, 0.0, 0.0, 0.0),
    4: (-0.38361, -1.2015e-01, 7.0322e-02, -3.0051e-02, 4.347e-03, 0.0, 0.0, 0.0),
    6: (-3.7586, -1.2952e-02, 1.2982e-02, 2.227e-03, -2.0795e-03, 0.0, 0.0, 0.0),
    7: (-89.603, -1.5784e-01, 1.945e-01, -1.1487e-01, 3.0343e-02, -3.1207e-03, 0.0, 0.0),
    8: (-27.279, -1.2944e-01, 1.8699e-01, -1.087e-01, 2.403e-02, 1.5088e-04, -4.1799e-04, 0.0),
    9: (2.7373, -8.2127e-02, 8.2677e-02, -4.7292e-02, 1.1704e-02, -4.3895e-04, 0.0, 0.0),
    10: (-89.741, -5.8663e-02, 1.6093e-02, 2.2265e-02, -1.0773e-02, 1.1272e-03, 0.0, 0.0),
    11: (-18.58, -1.2105e-01, 9.1385e-02, -5.149e-02, 3.6125e-02, -1.3288e-02, 1.702e-03, 0.0),
    12: (11.322, -6.2483e-02, 2.3129e-02, -4.2024e-02, 3.6979e-02, -1.8384e-02, 4.8636e-03, -5.4087e-04),
    13: (-5.3713, -1.9636e-03, 9.3172e-03, -3.0281e-02, 1.7123e-02, -4.8942e-03, 7.1616e-04, -4.0176e-05),
    14: (-4.8372, -1.6754e-02, 4.1616e-03, -4.5848e-02, 3.3391e-02, -1.0901e-02, 1.8087e-03, -1.2242e-04),
    15: (-4.6564, 6.1171e-02, -6.4107e-02, 2.6253e-02, -5.9641e-03, 7.8766e-04, -5.6801e-05, 1.726e-06),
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
