"""US10156702B2/embodiment-7: miniature camera lens, 6 elements, 3.99 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.99 / 2.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.191, None),  # 1: stop
    (1.992, 0.452, (1.545, 56)),
    (15.856, 0.062, None),
    (5.29, 0.23, (1.639, 23.5)),
    (2.039, 0.352, None),  # 5
    (0.0, -0.17, None),
    (2.972, 0.517, (1.544, 55.9)),
    (5.879, 0.279, None),
    (7.13, 0.321, (1.544, 55.9)),
    (90.783, 0.33, None),  # 10
    (2.613, 0.367, (1.544, 55.9)),
    (2.237, 0.407, None),
    (1.526, 0.639, (1.544, 55.9)),
    (1.274, 0.6, None),
    (0.0, 0.175, (1.517, 64.2)),  # 15
    (0.0, 0.402, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.5815, 6.7121e-04, -2.0779e-02, -6.9224e-03, -2.402e-02, 1.2136e-02, -5.0837e-03, 0.0),
    3: (-90.0, -2.3484e-02, 9.8106e-03, -1.2261e-01, 1.1771e-01, -5.0355e-02, 5.5903e-03, 0.0),
    4: (14.995, -5.0616e-02, 1.513e-01, -3.1319e-01, 3.2277e-01, -1.5225e-01, 2.3018e-02, 0.0),
    5: (-1.1108, -5.5338e-02, 2.1224e-01, -3.7912e-01, 4.1627e-01, -2.2898e-01, 4.596e-02, 0.0),
    7: (4.2005, -8.6499e-02, 1.3853e-01, -3.3087e-01, 4.6206e-01, -3.9078e-01, 1.9065e-01, -4.0859e-02),
    8: (5.1051, -4.3863e-02, -5.8258e-02, 1.9916e-01, -3.9662e-01, 3.7893e-01, -1.8998e-01, 3.9789e-02),
    9: (-1.0, -3.8684e-03, -2.2627e-01, 4.2583e-01, -4.7775e-01, 2.698e-01, -7.8907e-02, 8.8534e-03),
    10: (-1.0, 5.9922e-02, -3.8995e-01, 5.9033e-01, -4.9475e-01, 2.099e-01, -3.3706e-02, 0.0),
    11: (0.89856, 9.9239e-02, -2.6762e-01, 2.4936e-01, -1.6224e-01, 6.0459e-02, -1.1456e-02, 8.6238e-04),
    12: (-0.16057, -2.5835e-02, 1.1224e-02, -3.6194e-02, 2.1498e-02, -5.7611e-03, 7.515e-04, -3.9169e-05),
    13: (-4.4483, -1.6928e-01, 3.4337e-02, 5.8449e-03, -2.2154e-03, -2.632e-05, 5.9862e-05, -4.882e-06),
    14: (-3.3463, -1.2111e-01, 3.874e-02, -7.4667e-03, -1.9522e-06, 2.8683e-04, -4.6848e-05, 2.3937e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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
