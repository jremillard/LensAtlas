"""US10627603B2/embodiment-1: miniature camera lens, 6 elements, 7.69 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 7.69 / 2.29

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.774, None),  # 1: stop
    (2.231, 0.763, (1.544, 55.9)),
    (7.231, 0.38, None),
    (14.285, 0.581, (1.544, 55.9)),
    (-7.967, 0.1, None),  # 5
    (5.799, 0.24, (1.669, 19.5)),
    (2.334, 1.706, None),
    (17.407, 0.545, (1.65, 21.5)),
    (-23.567, 0.426, None),
    (-7.573, 0.24, (1.544, 55.9)),  # 10
    (3.423, 0.542, None),
    (3.791, 0.581, (1.669, 19.5)),
    (4.508, 0.35, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.602, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.11491, -2.4221e-03, 9.7935e-04, -4.3614e-05, 2.7521e-05, 6.8905e-05, 0.0, 0.0),
    3: (-8.9486, 1.337e-03, 7.8484e-03, -7.3867e-04, 5.15e-04, 4.8517e-06, 0.0, 0.0),
    4: (57.271, -4.4037e-03, 1.798e-02, -8.1722e-03, 2.3685e-03, -4.938e-04, -8.212e-06, 0.0),
    5: (-20.734, 1.533e-02, -9.4057e-03, 1.9982e-03, -1.0522e-03, 2.6779e-04, -4.4824e-05, 0.0),
    6: (-90.0, 2.8503e-02, -4.8782e-02, 4.3346e-02, -2.023e-02, 5.7599e-03, -7.8516e-04, 0.0),
    7: (-0.86281, -3.1316e-02, 2.3518e-02, -9.0153e-04, 3.0919e-03, 1.4767e-05, 0.0, 0.0),
    8: (90.0, -5.4945e-03, -4.2332e-02, 3.0615e-02, -1.3583e-02, 2.0829e-03, 0.0, 0.0),
    9: (89.934, 3.7447e-02, -9.6043e-02, 5.6883e-02, -1.4148e-02, -7.0956e-04, 7.7402e-04, -7.6554e-05),
    10: (9.4622, 7.8493e-02, -2.8525e-01, 2.06e-01, -5.4153e-02, -1.1035e-03, 2.7955e-03, -3.3795e-04),
    11: (-2.6094, -2.0552e-02, -1.1144e-01, 9.4535e-02, -3.6176e-02, 7.5291e-03, -8.3919e-04, 3.969e-05),
    12: (-4.3115, -1.9047e-01, 1.907e-01, -1.191e-01, 4.1983e-02, -8.3261e-03, 8.4022e-04, -3.2032e-05),
    13: (-9.9579, -2.0346e-01, 1.5877e-01, -7.5383e-02, 2.0831e-02, -3.2993e-03, 2.6929e-04, -8.3459e-06),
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
