"""US10895716B2/embodiment-10: wide-angle lens, 6 elements, 2.3 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 2.3 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.145, None),  # 1
    (-4.338, 0.427, (1.545, 56.1)),
    (-16.482, 0.826, None),
    (0.0, -0.052, None),  # 4: stop
    (2.291, 0.893, (1.582, 30.2)),  # 5
    (-1.111, 0.03, None),
    (-2.516, 0.25, (1.669, 19.4)),
    (1.9, 0.13, None),
    (18.071, 1.077, (1.582, 30.2)),
    (-0.906, 0.02, None),  # 10
    (-28.21, 0.317, (1.669, 19.4)),
    (-4.866, 0.148, None),
    (-10.506, 0.28, (1.669, 19.4)),
    (1.056, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),  # 15
    (0.0, 0.361, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (5.9653, 2.0746e-01, -1.3064e-01, 1.1055e-01, -7.3562e-02, 3.3899e-02, -9.0057e-03, 9.9251e-04, 0.0, 0.0),
    3: (30.878, 2.4759e-01, -3.5181e-02, -1.5176e-01, 3.7466e-01, -3.6827e-01, 1.9971e-01, -5.6233e-02, 0.0, 0.0),
    5: (-14.122, 1.181e-01, 6.072e-01, -6.7947e+00, 3.0412e+01, -6.9005e+01, 5.8825e+01, 0.0, 0.0, 0.0),
    6: (-0.56974, 4.6373e-01, -3.3569e+00, 9.8043e+00, -1.5398e+01, 1.0512e+01, -1.9792e+00, 0.0, 0.0, 0.0),
    7: (0.6156, -1.215e-01, -2.6399e+00, 8.4555e+00, -1.1762e+01, 4.9815e+00, 1.8418e+00, 0.0, 0.0, 0.0),
    8: (-3.9125, -3.3873e-01, 3.4084e-01, -1.07e-01, -1.4155e-01, 1.397e-01, -1.9731e-02, 0.0, 0.0, 0.0),
    9: (99.0, 1.1811e-01, 2.9202e-02, -5.5359e-01, 1.1398e+00, -1.1706e+00, 6.0029e-01, -1.2196e-01, 0.0, 0.0),
    10: (-1.0359, 4.6682e-01, -1.4185e+00, 3.2262e+00, -4.8998e+00, 4.7736e+00, -2.8138e+00, 9.0435e-01, -1.2059e-01, 0.0),
    11: (52.192, 7.509e-02, -3.0565e-01, 7.0625e-01, -1.3387e+00, 1.4288e+00, -9.2425e-01, 3.6405e-01, -7.8693e-02, 7.0246e-03),
    12: (-10.629, -2.4216e-02, 3.9792e-01, -8.2473e-01, 7.8591e-01, -4.2128e-01, 1.3588e-01, -2.6349e-02, 2.8466e-03, -1.3222e-04),
    13: (-2.7176, -3.6271e-02, -2.7762e-01, 4.4062e-01, -2.9398e-01, 1.1088e-01, -2.5404e-02, 3.5036e-03, -2.6672e-04, 8.5542e-06),
    14: (-1.1277, -4.6363e-01, 3.3148e-01, -1.6423e-01, 5.4835e-02, -1.2111e-02, 1.7124e-03, -1.451e-04, 6.4577e-06, -1.0938e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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
