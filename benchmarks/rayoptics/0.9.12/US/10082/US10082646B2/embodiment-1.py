"""US10082646B2/embodiment-1: wide-angle lens, 6 elements, 3.07 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.07 / 1.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.246, 0.275, (1.545, 56.1)),  # 1
    (100.0, -0.026, None),
    (0.0, 0.18, None),  # 3: stop
    (-8.083, 0.494, (1.534, 55.9)),
    (-1.94, -0.235, None),  # 5
    (0.0, 0.265, None),
    (2.634, 0.24, (1.639, 23.5)),
    (1.65, 0.487, None),
    (-1.509, 0.286, (1.614, 26)),
    (-3.235, 0.03, None),  # 10
    (-82.771, 0.756, (1.544, 56)),
    (-0.686, 0.03, None),
    (11.827, 0.5, (1.544, 56)),
    (0.724, 0.6, None),
    (0.0, 0.1, (1.517, 64.2)),  # 15
    (0.0, 0.656, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (4.4546, -1.1948e-01, -1.6719e-01, 3.0792e-01, -7.9723e-01, 8.8593e-01, -3.0794e-01, 0.0),
    2: (-90.0, -1.1399e-01, -7.0465e-02, -7.0072e-02, 2.3293e-01, -1.6088e-01, 9.6032e-02, 0.0),
    4: (73.713, 5.0529e-02, -9.2977e-02, 4.159e-01, -1.8937e+00, 4.065e+00, -3.9842e+00, 1.3023e+00),
    5: (0.42174, -5.8051e-03, -1.139e-01, -8.6648e-02, 8.5121e-01, -2.3342e+00, 2.7021e+00, -1.1989e+00),
    7: (-85.907, 1.4945e-01, -1.3734e+00, 3.1165e+00, -4.7471e+00, 4.0731e+00, -1.5538e+00, 1.3436e-01),
    8: (-14.112, 1.0784e-01, -4.9897e-01, 8.6308e-01, -9.8713e-01, 7.3034e-01, -3.0982e-01, 5.4519e-02),
    9: (-3.442, 1.505e-01, -7.8198e-01, 1.6475e+00, -1.7224e+00, 1.0512e+00, -3.8522e-01, 6.774e-02),
    10: (-71.12, -1.2599e-01, 3.1902e-02, 4.4577e-02, -2.5845e-01, 3.4276e-01, -1.8938e-01, 4.0167e-02),
    11: (-90.0, -1.8179e-01, 4.8169e-01, -6.234e-01, 4.7701e-01, -2.1863e-01, 5.3906e-02, -5.5184e-03),
    12: (-3.1443, -6.8708e-02, -5.5956e-02, 2.9046e-01, -2.4627e-01, 9.3501e-02, -1.7163e-02, 1.2347e-03),
    13: (-6.963, 8.0343e-03, -4.6193e-02, 1.6616e-02, -1.1386e-03, -4.0754e-04, 8.4328e-05, -4.8221e-06),
    14: (-5.5435, -4.2621e-02, 1.083e-02, -3.3854e-03, 8.4739e-04, -1.3887e-04, 1.263e-05, -4.7645e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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
