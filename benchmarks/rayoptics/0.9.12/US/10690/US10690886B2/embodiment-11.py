"""US10690886B2/embodiment-11: miniature camera lens, 7 elements, 4.32 mm, f/1.56. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.32 / 1.56

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.56, None),  # 1: stop
    (1.868, 0.605, (1.545, 56)),
    (4.355, 0.099, None),
    (2.849, 0.23, (1.669, 19.4)),
    (1.837, 0.336, None),  # 5
    (0.0, -0.213, None),
    (2.711, 0.5, (1.544, 56)),
    (10.257, 0.076, None),
    (0.0, 0.314, None),
    (7.974, 0.309, (1.669, 19.4)),  # 10
    (5.772, 0.218, None),
    (100.0, 0.338, (1.587, 32.3)),
    (5.137, 0.13, None),
    (1.981, 0.443, (1.564, 41.2)),
    (-100.0, 0.384, None),  # 15
    (3.826, 0.36, (1.544, 56)),
    (1.299, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.35, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.31266, 1.2444e-03, 6.4151e-03, -4.9901e-03, 2.8172e-03, -3.3543e-03, 1.3617e-03, 0.0, 0.0, 0.0),
    3: (8.0848, -6.4948e-02, 1.6207e-01, -2.5491e-01, 1.7436e-01, -5.3623e-02, 6.6142e-03, 0.0, 0.0, 0.0),
    4: (-27.518, -2.5073e-02, 2.2089e-01, -4.4071e-01, 3.6633e-01, -1.3158e-01, 1.6561e-02, 0.0, 0.0, 0.0),
    5: (-12.494, 4.099e-02, 1.3173e-01, -3.1279e-01, 2.2985e-01, -4.4975e-02, -5.8835e-03, 0.0, 0.0, 0.0),
    7: (-6.5584, -4.3069e-02, 1.3203e-01, -1.2548e-01, -7.9439e-03, 6.117e-02, -1.845e-02, 0.0, 0.0, 0.0),
    8: (52.001, -6.5122e-02, 5.4374e-02, -9.9357e-02, 1.0568e-01, -7.078e-02, 2.1027e-02, 0.0, 0.0, 0.0),
    10: (4.0508, -1.5798e-01, 1.7549e-01, -6.2656e-01, 1.0923e+00, -1.0481e+00, 5.1905e-01, -1.0249e-01, 0.0, 0.0),
    11: (9.1591, -1.0365e-01, 2.7919e-02, -1.1819e-01, 1.4111e-01, -9.6268e-02, 3.4908e-02, -4.3368e-03, 0.0, 0.0),
    12: (-90.0, -5.7084e-02, 1.0675e-01, -2.9938e-02, -9.6571e-02, 1.0194e-01, -4.4682e-02, 7.3838e-03, 0.0, 0.0),
    13: (-29.279, -2.6978e-01, 2.4321e-01, -8.1365e-02, -4.15e-03, 8.0896e-03, -1.472e-03, 5.6492e-05, 0.0, 0.0),
    14: (-1.6568, -1.1793e-01, 3.8362e-02, -8.3772e-02, 1.2626e-01, -1.1466e-01, 5.9719e-02, -1.7329e-02, 2.6048e-03, -1.5801e-04),
    15: (90.0, 1.185e-01, -1.2257e-01, 1.0401e-02, 5.1439e-02, -4.7628e-02, 2.1002e-02, -4.9973e-03, 6.1117e-04, -3.008e-05),
    16: (-13.808, -4.2666e-01, 3.3655e-01, -1.9857e-01, 8.8029e-02, -2.6057e-02, 4.8843e-03, -5.5585e-04, 3.5073e-05, -9.4214e-07),
    17: (-7.1366, -2.0832e-01, 1.5108e-01, -8.0431e-02, 2.9512e-02, -7.1023e-03, 1.0816e-03, -9.9502e-05, 5.0182e-06, -1.0595e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 10, 5: 12, 6: 14, 7: 16}  # number: front surface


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
