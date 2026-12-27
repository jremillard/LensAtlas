"""US10191252B2/embodiment-7: miniature camera lens, 7 elements, 2.99 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.99 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.223, None),  # 1: stop
    (1.162, 0.398, (1.545, 56.1)),
    (1.461, 0.072, None),
    (1.511, 0.299, (1.544, 56)),
    (3.731, 0.012, (1.55, 43.9)),  # 5
    (7.208, 0.24, (1.65, 21.5)),
    (2.462, 0.216, None),
    (6.034, 0.349, (1.544, 56)),
    (14.276, 0.232, None),
    (0.0, 0.458, (1.65, 21.5)),  # 10
    (15.178, 0.035, None),
    (1.209, 0.421, (1.584, 28.2)),
    (1.011, 0.2, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.542, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.10692, -6.4263e-02, 3.7587e-02, -4.1138e-01, 1.036e+00, -1.64e+00, 7.3065e-01, 0.0),
    3: (1.0232, -3.4946e-01, -3.106e-01, -1.8138e-02, -8.971e-02, 9.9679e-01, -7.0412e-01, 0.0),
    4: (-6.3796, -3.8901e-02, -4.3071e-01, -5.7115e-01, 2.2599e+00, -8.9447e-01, -2.5513e-01, 0.0),
    5: (17.371, -2.4569e+00, 1.2967e+01, -1.6611e+01, -3.4238e+01, 8.0844e+01, -3.3207e+01, 0.0),
    6: (-90.0, -5.2063e-02, -1.188e+00, 1.0061e+01, -3.7367e+01, 5.9407e+01, -3.3308e+01, 0.0),
    7: (-13.736, 6.6018e-02, 2.0059e-01, -1.3743e+00, 4.0342e+00, -6.4256e+00, 5.2883e+00, 0.0),
    8: (-90.0, -5.1016e-02, -2.3673e-01, 1.127e+00, -2.2479e+00, -3.2244e-01, 5.1236e+00, -4.4267e+00),
    9: (20.0, 4.789e-03, -9.9978e-01, 3.1304e+00, -5.2221e+00, 4.4921e+00, -1.592e+00, 0.0),
    10: (0.0, 4.4823e-01, -2.0124e+00, 4.3972e+00, -6.9749e+00, 7.2507e+00, -4.6258e+00, 1.3221e+00),
    11: (-36.044, 1.1686e-01, -6.3146e-01, 9.6924e-01, -8.5586e-01, 4.3659e-01, -1.186e-01, 1.3334e-02),
    12: (-8.8395, -3.8559e-01, -2.6732e-01, 7.2199e-01, -5.0297e-01, 1.6871e-01, -2.7658e-02, 1.7045e-03),
    13: (-5.0978, -3.3138e-01, 1.8762e-01, -6.4174e-02, 3.3038e-03, 4.5075e-03, -8.5684e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 4: 6, 5: 8, 6: 10, 7: 12}  # number: front surface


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
