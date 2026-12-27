"""US9952410B2/embodiment-10: wide-angle lens, 6 elements, 1.25 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.25 / 1.84

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-33.887, 0.3, (1.515, 56.5)),  # 1
    (1.309, 1.251, None),
    (-2.57, 1.035, (1.65, 21.5)),
    (-2.737, 1.094, None),
    (2.314, 0.63, (1.544, 55.9)),  # 5
    (-2.122, -0.18, None),
    (0.0, 0.512, None),  # 7: stop
    (-8.211, 0.634, (1.544, 55.9)),
    (-1.118, 0.068, None),
    (-1.591, 0.3, (1.66, 20.4)),  # 10
    (2.69, 0.08, None),
    (-7.121, 0.655, (1.515, 56.5)),
    (-1.564, 0.7, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.665, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-67.562, 3.2461e-03, -4.1018e-04, 3.4957e-05, -1.0305e-06, 0.0, 0.0),
    2: (-0.80512, -5.5118e-02, 2.2188e-02, -1.2893e-02, 4.1339e-03, 0.0, 0.0),
    3: (0.91837, -7.5963e-02, 5.9188e-02, -4.5652e-03, -4.5519e-03, 8.9159e-04, 0.0),
    4: (2.0001, 3.7486e-03, 2.4863e-02, 8.2182e-03, -7.5495e-03, 1.6933e-03, 0.0),
    5: (-16.88, 9.604e-02, -2.9999e-02, -3.3028e-01, 5.8213e-01, -3.8331e-01, 0.0),
    6: (-11.02, -1.412e-01, 1.6389e-01, -2.3382e-01, 1.4269e-01, -6.5929e-02, 0.0),
    8: (30.041, 2.3778e-02, 3.247e-01, -1.0637e+00, 1.3391e+00, -6.8491e-01, 0.0),
    9: (-0.95947, 8.1054e-01, -1.774e+00, 1.6378e+00, -6.7668e-01, 5.3425e-02, 0.0),
    10: (-0.48558, 5.0547e-01, -1.8106e+00, 2.5153e+00, -1.7253e+00, 4.7107e-01, 0.0),
    11: (-42.864, -1.3969e-03, -5.8791e-02, -4.6916e-02, 9.5415e-02, -3.8962e-02, 0.0),
    12: (33.765, 1.8013e-01, 4.9222e-01, -1.3926e+00, 1.2014e+00, -3.772e-01, 1.9647e-02),
    13: (-3.6373, 1.666e-01, 1.0181e-01, 1.762e-01, -5.7826e-01, 4.4334e-01, -1.0929e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
