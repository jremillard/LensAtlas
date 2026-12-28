"""US9864171B2/embodiment-5: miniature camera lens, 5 elements, 5.77 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.77 / 2.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.477, None),  # 1: stop
    (1.546, 0.775, (1.544, 55.9)),
    (26.184, 0.172, None),
    (11.517, 0.2, (1.65, 21.4)),
    (3.47, 0.25, None),  # 5
    (32.469, 0.746, (1.639, 23.5)),
    (6.869, 1.064, None),
    (-89.654, 0.461, (1.544, 55.9)),
    (2.888, 0.104, None),
    (8.875, 0.735, (1.639, 23.5)),  # 10
    (-85.981, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.542, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.2383, 7.8605e-04, 9.3296e-03, -2.2174e-03, -1.8722e-03, 1.9789e-03, 0.0, 0.0),
    3: (-78.184, -9.1337e-02, 2.2939e-01, -2.2666e-01, 1.0213e-01, -8.6224e-03, -5.1449e-03, 0.0),
    4: (27.294, -2.7447e-01, 9.3004e-01, -1.2585e+00, 9.661e-01, -3.7248e-01, 4.0933e-02, 0.0),
    5: (1.9279, -2.6335e-01, 9.7082e-01, -1.3344e+00, 1.206e+00, -4.6245e-01, 0.0, 0.0),
    6: (-90.0, -9.3068e-02, 9.1462e-02, 2.3971e-01, -5.9908e-01, 6.0951e-01, -2.3452e-01, 0.0),
    7: (38.34, -2.6406e-02, 2.1737e-02, 5.5912e-02, -1.148e-01, 1.1704e-01, -5.2694e-02, 0.0),
    8: (66.0, -1.4579e-01, -6.06e-02, 5.6341e-02, -1.2079e-02, 1.3682e-04, 2.7946e-04, -9.836e-04),
    9: (-0.37296, -1.487e-01, 2.4822e-03, 4.1844e-02, -3.0381e-02, 1.0014e-02, -1.6247e-03, 7.9101e-05),
    10: (-47.132, -9.9835e-02, 9.3684e-02, -4.9017e-02, 1.2874e-02, -2.1059e-03, 2.0096e-04, -2.3469e-05),
    11: (-84.0, -9.4121e-02, 6.2208e-02, -2.239e-02, 3.6874e-03, -2.8247e-04, -3.9217e-06, 1.3525e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
