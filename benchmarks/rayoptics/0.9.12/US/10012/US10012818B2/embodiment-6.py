"""US10012818B2/embodiment-6: miniature camera lens, 7 elements, 6.83 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.83 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (22.92669222, 0.782, (1.544, 55.96)),  # 1
    (-12.50533563, 0.101, None),
    (0.0, 0.1, None),  # 3: stop
    (3.414733165, 0.4, (1.642, 22.46)),
    (2.735872028, 0.627, None),  # 5
    (25.0700232, 1.114, (1.544, 55.96)),
    (-34.41000821, 0.21, None),
    (89.20096062, 1.274, (1.544, 55.96)),
    (-8.638595141, 0.56, None),
    (-2.047917945, 0.689, (1.642, 22.46)),  # 10
    (-2.463255196, 0.1, None),
    (6.29780764, 1.101, (1.544, 55.96)),
    (-7.792827475, 0.1, None),
    (1.817247142, 0.403, (1.642, 22.46)),
    (1.191109992, 1.139, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 2.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (85.19837, 2.374462e-03, -1.612226e-03, 5.288473e-04, -1.576862e-04, 3.075118e-05, -3.94419e-06, 1.933549e-07),
    2: (-90.0, -5.838686e-03, 4.395112e-03, -2.200633e-03, 6.372117e-04, -1.149037e-04, 1.062391e-05, -3.588671e-07),
    4: (-3.351396, -2.291764e-02, 9.276993e-03, -4.200876e-03, 1.117507e-03, -1.799793e-04, 1.16222e-05, 2.716061e-07),
    5: (-0.9397617, -3.213095e-02, 7.779255e-03, -2.12942e-03, 1.850027e-04, 5.21894e-05, -1.954396e-05, 1.98247e-06),
    6: (-19.16083, -2.459788e-03, 7.321283e-04, -2.008436e-03, 1.14253e-03, -3.532551e-04, 5.2677e-05, -3.502449e-06),
    7: (34.01159, -2.6878e-02, 8.896301e-03, -6.128646e-03, 2.252164e-03, -4.656386e-04, 5.089052e-05, -2.347679e-06),
    8: (90.0, -3.504567e-02, 1.368358e-02, -8.251017e-03, 2.801748e-03, -5.316745e-04, 5.254294e-05, -2.052826e-06),
    9: (-26.70809, -3.836182e-02, 9.267657e-03, -2.459905e-03, 4.634531e-04, -5.102977e-05, 2.681167e-06, -4.196504e-08),
    10: (-0.5682341, -2.612266e-02, 2.022422e-02, -5.24821e-03, 8.507499e-04, -7.181237e-05, 2.426471e-06, 4.30773e-09),
    11: (-0.6598428, -1.049654e-02, 8.397277e-03, -1.737698e-03, 2.058819e-04, -1.044135e-05, 4.48773e-08, 8.09427e-09),
    12: (-2.726292, 9.782575e-03, -1.182916e-03, -1.797794e-05, 6.239689e-06, -2.938476e-07, 5.83334e-09, -4.375e-11),
    13: (-90.0, 3.354961e-02, -4.67677e-03, 2.884197e-04, -8.28777e-06, 4.544651e-08, 2.55593e-09, -3.796e-11),
    14: (-5.542566, 2.468524e-03, -2.596987e-03, 3.240621e-04, -1.834018e-05, 5.321956e-07, -7.57607e-09, 4.053e-11),
    15: (-3.272144, -6.83634e-03, -3.91702e-04, 8.533027e-05, -5.100116e-06, 1.467939e-07, -2.08225e-09, 1.16e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
