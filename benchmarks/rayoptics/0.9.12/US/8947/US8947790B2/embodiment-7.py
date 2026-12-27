"""US8947790B2/embodiment-7: miniature camera lens, 5 elements, 3.56 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.56 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.463, 0.522, (1.543, 56.5)),  # 1
    (2.571, 0.092, None),
    (0.0, -0.04, None),  # 3: stop
    (1.92, 0.245, (1.64, 23.3)),
    (2.002, 0.43, None),  # 5
    (-7.289, 0.377, (1.544, 55.9)),
    (-3.457, 0.526, None),
    (-20.744, 0.362, (1.614, 25.6)),
    (16.031, 0.07, None),
    (2.002, 0.956, (1.544, 55.9)),  # 10
    (1.508, 0.45, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.193, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.0033892, -8.1325e-03, 9.1263e-02, -2.1414e-01, 3.2029e-01, -2.2055e-01, 4.3839e-02, 2.3345e-02),
    2: (-30.0, -9.9656e-02, -7.3385e-02, 7.5846e-01, -1.4211e+00, 1.2591e+00, -4.404e-01, -8.6199e-03),
    4: (-8.1468, -2.2497e-01, 3.2347e-02, 6.6094e-01, -1.1921e+00, 9.7593e-01, -3.3986e-01, -3.0375e-02),
    5: (-1.9941, -6.0058e-02, -1.7403e-02, 2.7069e-01, -9.401e-02, -1.7265e-01, 1.6754e-01, -4.5365e-10),
    6: (-14.767, -9.0219e-02, -1.7383e-01, -2.2241e-01, 2.1177e+00, -5.0416e+00, 5.2256e+00, -1.8872e+00),
    7: (-7.1288, -9.092e-02, -6.4426e-02, -5.7845e-01, 1.9204e+00, -2.6704e+00, 1.7421e+00, -4.0295e-01),
    8: (-30.0, 3.0849e-01, -5.7413e-01, 5.4682e-01, -3.8122e-01, 1.5436e-01, -3.1792e-02, 2.6307e-03),
    9: (-0.99567, 1.2123e-01, -1.6223e-01, 8.6654e-02, -3.8279e-02, 1.237e-02, -2.1491e-03, 1.4402e-04),
    10: (-2.4829, -3.3028e-01, 2.0134e-01, -7.2059e-02, 1.6718e-02, -2.43e-03, 1.9987e-04, -7.0845e-06),
    11: (-3.2763, -1.5022e-01, 8.5475e-02, -3.8586e-02, 1.133e-02, -1.9635e-03, 1.7934e-04, -6.599e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
