"""US10663693B2/embodiment-3: miniature camera lens, 7 elements, 4.74 mm, f/1.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.74 / 1.56

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.668, None),  # 1: stop
    (1.966, 0.989, (1.545, 56.1)),
    (10.245, 0.035, None),
    (15.581, 0.25, (1.669, 19.5)),
    (4.942, 0.319, None),  # 5
    (4.928, 0.25, (1.669, 19.5)),
    (4.545, 0.126, None),
    (0.0, 0.076, None),
    (13.551, 0.557, (1.544, 56)),
    (64.246, 0.355, None),  # 10
    (10.656, 0.361, (1.566, 37.4)),
    (3.444, 0.108, None),
    (2.069, 0.409, (1.544, 56)),
    (-30.37, 0.417, None),
    (3.663, 0.35, (1.544, 56)),  # 15
    (1.285, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.36, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.21816, 5.51885e-03, -8.43054e-03, 1.67859e-02, -1.52809e-02, 6.92181e-03, -1.28823e-03, 0.0, 0.0, 0.0),
    3: (30.407, -6.9775e-02, 8.6021e-02, -6.8554e-02, 3.4386e-02, -1.0007e-02, 1.1273e-03, 0.0, 0.0, 0.0),
    4: (85.082, -6.8898e-02, 9.8983e-02, -7.2066e-02, 3.1516e-02, -6.8747e-03, 6.8974e-04, 0.0, 0.0, 0.0),
    5: (5.9392, -2.5677e-02, 2.8402e-02, -1.1791e-02, -4.915e-03, 4.7073e-03, 0.0, 0.0, 0.0, 0.0),
    6: (-99.0, 5.3139e-02, -2.6216e-01, 4.5827e-01, -5.5241e-01, 3.8372e-01, -1.3499e-01, 1.8789e-02, 0.0, 0.0),
    7: (-24.445, 3.3475e-03, -1.2835e-01, 2.5345e-01, -3.1393e-01, 2.1273e-01, -6.7852e-02, 8.1101e-03, 0.0, 0.0),
    9: (58.499, -2.4e-02, -5.1015e-02, 9.5628e-02, -9.992e-02, 4.8796e-02, -8.4789e-03, 0.0, 0.0, 0.0),
    10: (36.148, -3.0781e-02, -5.2067e-02, 8.5451e-02, -8.7664e-02, 4.9333e-02, -1.4742e-02, 1.8272e-03, 0.0, 0.0),
    11: (19.18, -8.5505e-02, 4.4127e-02, -3.2927e-02, 6.3176e-03, -1.1997e-03, 6.0864e-04, -8.9069e-05, 0.0, 0.0),
    12: (-17.865, -1.9586e-01, 5.9082e-02, 2.6056e-02, -4.2868e-02, 1.975e-02, -3.8701e-03, 2.7761e-04, 0.0, 0.0),
    13: (-9.4429, 5.757e-02, -1.5341e-01, 1.7006e-01, -1.5766e-01, 9.1735e-02, -3.1981e-02, 6.5088e-03, -7.0794e-04, 3.1535e-05),
    14: (84.758, 1.1391e-01, -1.2293e-02, -8.7512e-02, 7.2954e-02, -3.0262e-02, 7.4958e-03, -1.1121e-03, 9.0744e-05, -3.1227e-06),
    15: (-89.976, -2.913e-01, 1.8859e-01, -8.3241e-02, 2.6766e-02, -5.8235e-03, 8.165e-04, -7.036e-05, 3.3879e-06, -6.9807e-08),
    16: (-8.3553, -1.5114e-01, 9.4225e-02, -4.2585e-02, 1.2867e-02, -2.5061e-03, 3.0662e-04, -2.2605e-05, 9.1408e-07, -1.5533e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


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
