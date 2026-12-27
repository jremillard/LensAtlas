"""US9977224B2/embodiment-3: miniature camera lens, 6 elements, 5.88 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.88 / 1.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.914, None),  # 1: stop
    (2.335, 1.8, (1.535, 55.8)),
    (-5.354, 0.152, None),
    (-4.969, 0.215, (1.66, 20.4)),
    (-64.883, 0.043, None),  # 5
    (5.22, 0.447, (1.535, 55.8)),
    (3.288, 0.988, None),
    (66.483, 0.432, (1.639, 23.3)),
    (-12.045, 0.052, None),
    (-3.839, 0.385, (1.583, 30.2)),  # 10
    (5.834, 0.05, None),
    (3.705, 1.192, (1.639, 23.3)),
    (6.017, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.344, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.4452, 1.1335e-02, -1.4322e-03, 9.9625e-04, -2.9175e-04, 1.6448e-05, 0.0, 0.0),
    3: (5.6197, 8.6447e-02, -5.3809e-02, 1.9506e-02, -3.68e-03, 2.9839e-04, 0.0, 0.0),
    4: (-7.5061, 2.4004e-01, -2.1133e-01, 9.5299e-02, -2.0244e-02, 1.6744e-03, 0.0, 0.0),
    5: (-90.0, 3.3215e-01, -2.358e-01, 2.5034e-02, 3.9827e-02, -1.0574e-02, 0.0, 0.0),
    6: (-19.362, 1.841e-01, -6.2406e-02, -8.2844e-02, 7.5382e-02, -1.6042e-02, 0.0, 0.0),
    7: (-16.745, 3.2899e-02, 1.947e-02, -4.6619e-02, 2.8216e-02, -6.5063e-03, 0.0, 0.0),
    8: (90.0, -1.1171e-01, 8.6364e-02, -1.7775e-01, 1.5137e-01, -8.3122e-02, 2.0303e-02, 0.0),
    9: (-27.68, -2.8885e-01, 3.1151e-01, -3.3464e-01, 2.5473e-01, -1.132e-01, 2.1226e-02, 0.0),
    10: (-8.6024, -1.9301e-01, 2.2762e-01, -2.2493e-01, 1.7446e-01, -7.787e-02, 1.3516e-02, 0.0),
    11: (0.17933, -4.6258e-02, 1.1896e-02, 3.5337e-03, -6.4796e-03, 2.2069e-03, -2.4893e-04, 0.0),
    12: (-34.171, -4.7344e-02, -2.2229e-02, 5.0593e-02, -3.4368e-02, 1.1691e-02, -1.9836e-03, 1.3283e-04),
    13: (4.9397, -4.9004e-02, 3.9769e-03, 1.1691e-03, -8.2575e-04, 1.7145e-04, -1.1313e-05, -1.8092e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
