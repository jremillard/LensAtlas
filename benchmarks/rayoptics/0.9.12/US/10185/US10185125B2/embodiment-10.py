"""US10185125B2/embodiment-10: miniature camera lens, 5 elements, 3.12 mm, f/1.95. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.12 / 1.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.174, None),  # 1: stop
    (1.55, 0.569, (1.544, 56)),
    (2.668, 0.115, None),
    (3.455, 0.481, (1.544, 56)),
    (-3.458, 0.082, None),  # 5
    (-3.321, 0.231, (1.671, 19.3)),
    (-100.0, -0.044, None),
    (0.0, 0.322, None),
    (56.284, 0.767, (1.633, 23.4)),
    (-1.642, 0.147, None),  # 10
    (6.792, 0.363, (1.603, 28.5)),
    (0.912, 0.6, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.201, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.7248, -1.1793e-01, 4.972e-02, -5.9165e-01, 1.0072e+00, -1.0589e+00, 2.8286e-01, 0.0),
    3: (-2.8496, -1.1195e-01, -3.5672e-01, 4.4756e-01, -1.0106e+00, 1.1408e+00, 0.0, 0.0),
    4: (-0.0000049881, -1.4103e-01, -3.0157e-01, 2.0672e-01, -1.544e+00, 3.5378e+00, -1.8582e+00, 0.0),
    5: (1.3038, -5.9051e-01, 1.1824e+00, -1.6096e+00, 9.5199e-01, -1.6358e-01, 0.0, 0.0),
    6: (12.09, -8.9503e-01, 2.6658e+00, -3.7009e+00, 3.0181e+00, -2.5089e+00, 1.5939e+00, 0.0),
    7: (-36.637, -5.4661e-01, 1.3805e+00, -1.8577e+00, 1.4061e+00, -9.648e-01, 4.6601e-01, 0.0),
    9: (-59.003, -1.0764e-01, 1.0212e-01, -1.3544e+00, 4.162e+00, -6.5868e+00, 5.2298e+00, -1.8236e+00),
    10: (-5.5101, 9.8234e-02, -5.2315e-01, 5.3408e-01, -3.265e-01, 2.4696e-01, -2.051e-01, 6.6802e-02),
    11: (-82.139, -5.9732e-01, 5.4083e-01, -1.5172e+00, 2.72e+00, -2.3865e+00, 1.0037e+00, -1.6129e-01),
    12: (-5.8795, -2.7345e-01, 1.8544e-01, -7.646e-02, 1.8371e-02, -2.2332e-03, 5.3658e-05, 9.5359e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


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
