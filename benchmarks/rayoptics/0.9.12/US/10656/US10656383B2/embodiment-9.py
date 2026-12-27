"""US10656383B2/embodiment-9: wide-angle lens, 6 elements, 2.81 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.81 / 1.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-3.12, 0.343, (1.545, 56)),  # 1
    (-2.536, 0.032, None),
    (1.397, 0.278, (1.584, 28.2)),
    (1.294, 0.211, None),
    (0.0, 0.123, None),  # 5: stop
    (5.023, 0.589, (1.544, 55.9)),
    (-2.246, -0.168, None),
    (0.0, 0.4, None),
    (-2.154, 0.28, (1.66, 20.4)),
    (-9.017, 0.25, None),  # 10
    (-3.846, 0.665, (1.544, 55.9)),
    (-0.666, 0.03, None),
    (3.216, 0.424, (1.544, 55.9)),
    (0.633, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),  # 15
    (0.0, 0.59, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-41.16, 1.1654e-01, -8.3571e-02, 5.71e-02, -2.3403e-02, 5.2354e-03, -5.0977e-04, 0.0),
    2: (-62.026, 9.4912e-02, -7.7272e-02, 8.2441e-02, -5.3583e-02, 1.6955e-02, -2.0899e-03, 0.0),
    3: (-1.8875, 2.4592e-02, -5.6331e-01, 1.2874e+00, -1.7094e+00, 1.1806e+00, -3.1363e-01, 0.0),
    4: (-4.0443, -1.5702e-01, 7.3495e-01, -3.1054e+00, 8.4197e+00, -1.2246e+01, 7.603e+00, 0.0),
    6: (-11.265, -1.395e-02, -7.2493e-02, 2.2277e-01, -6.583e-01, 4.0942e-01, 1.231e-01, 0.0),
    7: (0.70964, -2.0008e-01, -1.5141e-02, 1.2715e-01, -2.236e-01, 4.0628e-02, 5.2848e-03, 5.9143e-02),
    9: (1.5772, -5.3674e-01, 6.9861e-01, -1.4189e+00, 4.363e+00, -7.45e+00, 6.4482e+00, -2.197e+00),
    10: (-16.091, -4.4016e-01, 7.0161e-01, -1.1705e+00, 1.9647e+00, -2.1306e+00, 1.2185e+00, -2.7465e-01),
    11: (4.1308, -9.697e-02, 2.0776e-01, -4.5234e-01, 6.7031e-01, -5.4995e-01, 2.2372e-01, -3.4843e-02),
    12: (-3.9628, -2.3065e-01, 3.328e-01, -4.0034e-01, 3.1324e-01, -1.2098e-01, 1.9709e-02, -7.9634e-04),
    13: (-5.5328, -1.2686e-01, 2.5341e-02, -2.3152e-03, 1.6897e-03, -6.3541e-04, 9.0597e-05, -4.5497e-06),
    14: (-5.2875, -8.3348e-02, 3.1564e-02, -1.0588e-02, 2.4239e-03, -3.45e-04, 2.6907e-05, -8.573e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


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
