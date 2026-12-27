"""US10901183B2/embodiment-1: miniature camera lens, 7 elements, 3.28 mm, f/1.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.28 / 1.58

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.851, 0.626, (1.545, 56)),  # 1
    (8.525, 0.042, None),
    (0.0, 0.015, None),  # 3: stop
    (2.097, 0.22, (1.66, 20.4)),
    (1.561, 0.275, None),  # 5
    (4.337, 0.308, (1.544, 55.9)),
    (6.778, 0.134, None),
    (12.921, 0.516, (1.544, 55.9)),
    (-20.001, 0.142, None),
    (-1.889, 0.22, (1.614, 26)),  # 10
    (-2.288, 0.035, None),
    (2.913, 0.678, (1.544, 55.9)),
    (3.741, 0.186, None),
    (1.472, 0.676, (1.511, 56.8)),
    (1.126, 0.5, None),  # 15
    (0.0, 0.18, (1.517, 64.2)),
    (0.0, 0.04, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.10059, -3.0811e-02, 1.6076e-01, -4.2893e-01, 6.4586e-01, -5.5595e-01, 2.5638e-01, -4.9977e-02),
    2: (-89.036, -2.3183e-01, 7.9396e-01, -1.5405e+00, 1.8952e+00, -1.4493e+00, 6.2236e-01, -1.1576e-01),
    4: (-15.876, -2.2927e-01, 7.8733e-01, -1.4897e+00, 1.7513e+00, -1.2306e+00, 4.5918e-01, -6.962e-02),
    5: (-11.101, 1.1289e-01, -2.958e-01, 1.0386e+00, -2.1056e+00, 2.3956e+00, -1.4206e+00, 3.4429e-01),
    6: (-26.562, -4.5477e-02, 2.5417e-01, -8.698e-01, 1.5902e+00, -1.6647e+00, 8.5395e-01, -1.5318e-01),
    7: (-63.307, -2.5332e-02, -3.3875e-02, 1.9253e-01, -5.0824e-01, 6.4228e-01, -4.2314e-01, 1.1132e-01),
    8: (-22.317, -1.232e-01, 1.8174e-01, -4.4203e-01, 5.5527e-01, -3.4594e-01, 9.8157e-02, -9.5333e-03),
    9: (90.0, -3.3343e-01, 3.5439e-01, -4.2578e-01, 4.7504e-01, -3.5728e-01, 1.4421e-01, -2.301e-02),
    10: (0.76828, -3.0604e-01, 7.6879e-01, -6.9749e-01, 3.6871e-01, -1.1971e-01, 2.2347e-02, -1.2122e-03),
    11: (-8.3156, -2.0928e-01, 3.3855e-01, -1.698e-01, -5.2905e-02, 9.0933e-02, -3.3976e-02, 4.21e-03),
    12: (-0.34497, -1.6537e-02, -1.009e-01, 1.1264e-01, -7.2811e-02, 2.111e-02, -2.1472e-03, 0.0),
    13: (-90.0, -5.2058e-02, 6.0332e-02, -3.663e-02, 8.5202e-03, -7.8587e-04, 1.9965e-05, 0.0),
    14: (-3.472, -4.2495e-01, 2.7147e-01, -1.0521e-01, 2.6247e-02, -3.9896e-03, 3.3387e-04, -1.1799e-05),
    15: (-1.3424, -2.9487e-01, 1.6851e-01, -6.1948e-02, 1.4113e-02, -1.9077e-03, 1.3886e-04, -4.1755e-06),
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
