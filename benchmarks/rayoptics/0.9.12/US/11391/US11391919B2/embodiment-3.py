"""US11391919B2/embodiment-3: telephoto lens, 6 elements, 13.85 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 13.85 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.031, None),  # 1
    (3.372, 1.645, (1.613, 59)),
    (75.663, 0.035, None),
    (107.277, 0.458, (1.634, 23.8)),
    (10.271, 0.161, None),  # 5
    (3.928, 0.25, (1.774, 47.2)),
    (2.679, 0.41, None),
    (0.0, 0.262, None),  # 8: stop
    (-6.55, 0.968, (1.544, 56)),
    (-2.937, 0.05, None),  # 10
    (79.435, 0.815, (1.639, 23.5)),
    (3.215, 0.239, None),
    (0.0, -0.072, None),
    (8.294, 1.539, (1.72, 12.5)),
    (31.679, 3.0, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 3.396, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.52023, 1.1772e-03, 7.455e-05, 1.4877e-04, -4.5612e-05, 8.3861e-06, -7.4737e-07, 2.7295e-08),
    3: (-99.0, 8.0805e-03, -4.875e-03, 2.1538e-03, -5.6827e-04, 1.1681e-04, -1.7019e-05, 1.0969e-06),
    4: (-99.0, 4.2534e-02, -2.2836e-02, 5.3642e-03, -3.321e-04, -8.7201e-05, 1.5194e-05, -5.9974e-07),
    5: (21.649, 4.9029e-02, -2.5336e-02, -3.8443e-03, 6.9874e-03, -2.5488e-03, 4.1099e-04, -2.5774e-05),
    6: (-17.611, -4.5738e-02, 1.7767e-02, -3.542e-03, 9.4127e-04, -3.4803e-04, 6.6393e-05, -4.6964e-06),
    7: (-8.8961, -4.7724e-02, 3.0675e-02, -4.4158e-03, -1.4838e-03, 6.8866e-04, -8.1213e-05, 0.0),
    9: (-53.414, 2.0744e-02, 7.1985e-03, -4.774e-03, 1.2851e-03, -8.9039e-05, 0.0, 0.0),
    10: (-9.971, 1.3593e-02, 1.7727e-03, -4.328e-03, 1.0317e-03, -6.714e-06, 0.0, 0.0),
    11: (90.0, -3.7042e-02, 4.9284e-03, 2.3015e-03, -4.474e-03, 1.7968e-03, -2.325e-04, 0.0),
    12: (1.6017, -8.2884e-02, 2.5447e-02, 2.17e-03, -7.7175e-03, 3.0124e-03, -3.9008e-04, 0.0),
    14: (10.39, -7.7133e-03, -1.0074e-02, 1.6115e-02, -1.0245e-02, 2.9815e-03, -3.3216e-04, 0.0),
    15: (-39.097, -5.3806e-04, -1.461e-03, 7.497e-04, -2.2719e-04, -2.0004e-06, 1.618e-05, -2.5686e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 14}  # number: front surface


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
