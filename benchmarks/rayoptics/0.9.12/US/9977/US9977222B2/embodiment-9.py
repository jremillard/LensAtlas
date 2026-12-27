"""US9977222B2/embodiment-9: miniature camera lens, 6 elements, 3.89 mm, f/2.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.89 / 2.28

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.246, None),  # 1: stop
    (1.481, 0.495, (1.545, 56.1)),
    (21.556, 0.055, None),
    (6.901, 0.2, (1.633, 23.4)),
    (2.468, 0.322, None),  # 5
    (12.76, 0.334, (1.545, 56.1)),
    (-18.401, 0.229, None),
    (-2.628, 0.325, (1.66, 20.4)),
    (-3.171, 0.192, None),
    (5.691, 0.505, (1.545, 56.1)),  # 10
    (4.238, 0.208, None),
    (1.826, 0.683, (1.545, 56.1)),
    (1.434, 0.5, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.407, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.22657, 4.4458e-03, 8.4689e-03, 1.1479e-02, -1.8157e-01, 3.1603e-01, -2.3433e-01, 0.0),
    3: (89.806, -1.4976e-01, 5.6075e-01, -1.3307e+00, 1.9355e+00, -1.7568e+00, 6.4059e-01, 0.0),
    4: (8.222, -2.5511e-01, 1.003e+00, -2.3088e+00, 3.6908e+00, -3.4439e+00, 1.3251e+00, 0.0),
    5: (0.67332, -1.5952e-01, 5.6011e-01, -1.005e+00, 1.2813e+00, -5.5162e-01, -7.7341e-02, 0.0),
    6: (31.334, -1.4976e-01, -1.3201e-01, 7.1474e-01, -1.9848e+00, 2.8128e+00, -1.3102e+00, 0.0),
    7: (69.002, -1.602e-01, -1.9698e-02, 2.626e-01, -5.8318e-01, 6.3839e-01, -1.6825e-01, -3.4739e-02),
    8: (4.7153, -9.0443e-02, 2.1192e-01, 5.5814e-04, -9.2947e-02, 6.1418e-02, -1.2485e-02, 0.0),
    9: (-3.4985, -7.6072e-02, 6.6048e-03, 1.8485e-01, -1.8491e-01, 9.3621e-02, -3.1779e-02, 5.3715e-03),
    10: (5.2549, 9.128e-02, -2.9622e-01, 3.1878e-01, -2.4621e-01, 1.2098e-01, -3.3011e-02, 3.7773e-03),
    11: (-82.386, 1.1323e-01, -1.2814e-01, 6.3796e-02, -2.2121e-02, 5.1664e-03, -7.2933e-04, 4.5865e-05),
    12: (-2.0004, -3.1315e-01, 1.9848e-01, -9.1872e-02, 2.7334e-02, -4.7058e-03, 4.2811e-04, -1.6007e-05),
    13: (-1.0205, -2.7083e-01, 1.3981e-01, -5.7565e-02, 1.4998e-02, -2.3034e-03, 1.918e-04, -6.6755e-06),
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
