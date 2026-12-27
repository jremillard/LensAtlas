"""US10627600B2/embodiment-1: miniature camera lens, 7 elements, 3.75 mm, f/1.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.75 / 1.47

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.741, 0.362, (1.545, 56.1)),  # 1
    (4.311, 0.07, None),
    (0.0, 0.084, None),  # 3: stop
    (5.839, 0.719, (1.486, 85.2)),
    (-2.833, 0.02, None),  # 5
    (3.076, 0.254, (1.66, 20.4)),
    (1.802, 0.633, None),
    (12.523, 0.225, (1.688, 18.7)),
    (5.368, 0.104, None),
    (-5.416, 0.546, (1.529, 45.4)),  # 10
    (-1.409, 0.049, None),
    (4.602, 0.479, (1.544, 56)),
    (3.712, 0.529, None),
    (5.553, 0.322, (1.544, 56)),
    (1.452, 0.5, None),  # 15
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.212, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.3278, -3.8604e-02, -8.0354e-03, -3.4423e-02, 2.3233e-02, -4.0382e-03, 0.0, 0.0),
    2: (-38.81, -2.1847e-02, -1.1098e-01, 8.8827e-02, -2.9004e-02, 3.8656e-03, 0.0, 0.0),
    4: (16.168, -3.1467e-02, -6.0814e-02, 7.0796e-02, -2.315e-02, -6.0942e-04, 0.0, 0.0),
    5: (-27.797, -4.3293e-02, -2.6689e-03, 6.767e-03, -5.9985e-03, 9.9107e-04, 0.0, 0.0),
    6: (2.4691, -1.0342e-01, 3.2631e-02, -4.8915e-02, 2.5898e-02, -3.4889e-03, 0.0, 0.0),
    7: (0.12641, -1.9748e-01, 1.6885e-01, -1.8543e-01, 1.1047e-01, -3.4933e-02, 4.2679e-03, 0.0),
    8: (55.419, -1.5907e-01, 3.1393e-02, 4.9024e-03, 1.0769e-03, -1.8482e-02, 6.7911e-03, 0.0),
    9: (2.287, -2.5336e-01, 2.1069e-01, -1.4249e-01, 5.1277e-02, -1.1942e-02, 1.9445e-03, 0.0),
    10: (0.60392, -1.8813e-01, 4.7539e-01, -5.2214e-01, 3.1408e-01, -1.0462e-01, 1.7978e-02, -1.2341e-03),
    11: (-1.0242, 9.2434e-02, -3.1967e-02, -5.718e-03, 2.5503e-03, 7.2462e-03, -3.9775e-03, 5.9268e-04),
    12: (-49.926, 1.9557e-01, -2.5622e-01, 1.6825e-01, -7.7761e-02, 2.4105e-02, -4.6799e-03, 4.1772e-04),
    13: (1.286, 3.4753e-02, -7.9605e-02, 3.316e-02, -6.9439e-03, 3.6855e-04, 1.0422e-04, -1.3103e-05),
    14: (-0.62566, -2.0527e-01, 2.8546e-02, 2.1677e-02, -9.829e-03, 1.7746e-03, -1.5507e-04, 5.4001e-06),
    15: (-4.8175, -1.2623e-01, 4.3883e-02, -8.5332e-03, 1.1235e-03, -1.1137e-04, 7.4025e-06, -2.2458e-07),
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
