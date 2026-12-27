"""US11579412B2/embodiment-4: miniature camera lens, 8 elements, 8.78 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 8.78 / 1.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.045, None),  # 1: stop
    (2.879, 1.156, (1.545, 56.1)),
    (9.228, 0.06, None),
    (14.984, 0.33, (1.669, 19.5)),
    (7.089, 0.298, None),  # 5
    (8.415, 0.437, (1.544, 56)),
    (11.505, 0.242, None),
    (0.0, 0.301, None),
    (99.01, 0.36, (1.669, 19.5)),
    (26.464, 0.32, None),  # 10
    (21.743, 0.41, (1.566, 37.4)),
    (99.01, 0.739, None),
    (23.076, 0.46, (1.614, 26)),
    (31.98, 0.564, None),
    (5.314, 0.938, (1.566, 37.4)),  # 15
    (5.253, 1.03, None),
    (-5.523, 0.819, (1.534, 55.9)),
    (99.01, 0.4, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.316, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.14333, -1.5877e-03, 1.3391e-03, -1.1368e-03, 5.1921e-04, -1.3925e-04, 1.9783e-05, -1.2517e-06, 0.0, 0.0),
    3: (-89.079, -4.9261e-03, 8.5371e-03, -1.4315e-03, -1.2966e-03, 7.1962e-04, -1.3656e-04, 9.0421e-06, 0.0, 0.0),
    4: (28.768, -2.084e-02, 2.0056e-02, -7.0535e-03, 4.5236e-04, 4.2239e-04, -1.1199e-04, 8.3811e-06, 0.0, 0.0),
    5: (4.9263, -8.8828e-03, 9.8981e-03, -2.5982e-03, -6.1108e-04, 6.1199e-04, -1.2659e-04, 7.3258e-06, 0.0, 0.0),
    6: (-35.674, -1.8244e-03, -2.9158e-03, 7.8122e-03, -6.8389e-03, 3.6039e-03, -1.127e-03, 2.1745e-04, -2.4529e-05, 1.2604e-06),
    7: (0.0, -8.9703e-03, 3.0748e-03, -5.1969e-04, -3.8645e-04, 6.6481e-04, -3.1083e-04, 6.7627e-05, -5.4957e-06, 0.0),
    9: (0.0, -1.9739e-02, -7.17e-03, 1.0574e-02, -1.0263e-02, 5.959e-03, -2.1146e-03, 4.3764e-04, -4.6038e-05, 1.6037e-06),
    10: (0.0, -1.9521e-02, 8.1571e-04, -6.1733e-03, 8.606e-03, -6.1184e-03, 2.4594e-03, -5.6436e-04, 6.8883e-05, -3.4511e-06),
    11: (-10.805, -5.6213e-03, -8.8414e-03, 5.7112e-03, -1.5663e-03, -6.2335e-05, 1.3805e-04, -3.2494e-05, 3.2242e-06, -1.1963e-07),
    12: (0.0, -4.4183e-03, -9.3285e-03, 5.5692e-03, -1.6769e-03, 2.4276e-04, -8.2014e-06, -1.8732e-06, 2.1595e-07, -6.8235e-09),
    13: (28.456, 5.2749e-04, -6.9913e-03, 1.2244e-03, -1.2148e-04, 1.4127e-05, -3.1528e-06, 3.819e-07, -1.542e-08, 0.0),
    14: (0.0, -5.5161e-03, -3.4727e-03, 5.1944e-04, -2.0535e-05, 3.1123e-06, -8.1421e-07, 7.916e-08, -3.3984e-09, 5.6052e-11),
    15: (-0.2105, -2.5345e-02, 7.4899e-04, -6.3532e-05, 2.6827e-05, -3.0073e-06, 1.5071e-07, -3.6441e-09, 3.5992e-11, -4.3429e-14),
    16: (0.0, -1.6039e-02, -5.6224e-04, 3.4904e-04, -5.7048e-05, 5.6062e-06, -3.5113e-07, 1.3272e-08, -2.7022e-10, 2.2483e-12),
    17: (-1.0, -8.1335e-03, -6.4442e-04, 3.8824e-04, -4.6977e-05, 2.8468e-06, -9.8932e-08, 2.0005e-09, -2.1877e-11, 9.9628e-14),
    18: (0.0, -9.9771e-03, -4.1563e-04, 2.3717e-04, -2.8496e-05, 1.847e-06, -7.2143e-08, 1.6856e-09, -2.1585e-11, 1.1607e-13),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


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
