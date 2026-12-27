"""US8736977B2/embodiment-1: miniature camera lens, 5 elements, 4.22 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.22 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.151, None),  # 1: stop
    (1.73211, 0.675, (1.544, 55.9)),
    (-7.0763, 0.064, None),
    (-4.8658, 0.24, (1.64, 23.3)),
    (-50.0, 0.548, None),  # 5
    (-1.30097, 0.252, (1.64, 23.3)),
    (-1.68184, 0.346, None),
    (-1.88126, 0.661, (1.544, 55.9)),
    (-1.43931, 0.03, None),
    (3.0505, 0.985, (1.535, 56.3)),  # 10
    (1.51904, 0.7, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.47, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.22153, 2.76324e-02, -3.57898e-02, 5.8627e-02, -6.91038e-02, 0.0, 0.0, 0.0),
    3: (-79.2031, -3.94179e-02, -1.3399e-02, -2.42132e-02, -1.69745e-02, 0.0, 0.0, 0.0),
    4: (-11.6048, -5.41326e-03, -4.53773e-03, -2.50558e-02, 0.0, 0.0, 0.0, 0.0),
    5: (1.0, -3.63623e-02, -1.22086e-02, -3.97023e-02, 0.0, 0.0, 0.0, 0.0),
    6: (0.3981, -7.36565e-02, 8.39436e-02, 6.63067e-03, 7.27529e-02, 0.0, 0.0, 0.0),
    7: (-1.00584, -1.20893e-03, 3.18526e-02, 1.01091e-02, 2.67434e-02, 0.0, 0.0, 0.0),
    8: (1.0, 2.28842e-01, -1.99682e-01, 1.2746e-01, -4.83102e-02, 8.54075e-03, 0.0, 0.0),
    9: (-0.846162, 4.96668e-02, -3.7366e-03, 4.23821e-03, -7.6929e-03, 8.09703e-03, -3.31197e-03, 4.37923e-04),
    10: (-11.9762, -1.18192e-01, 6.04371e-02, -1.42501e-02, 1.76777e-03, -1.01802e-04, 1.2485e-06, 0.0),
    11: (-5.92688, -6.03296e-02, 1.93083e-02, -4.495e-03, 6.14771e-04, -4.00762e-05, 7.19861e-07, 0.0),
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
