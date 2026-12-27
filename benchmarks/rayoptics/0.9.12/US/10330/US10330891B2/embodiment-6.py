"""US10330891B2/embodiment-6: miniature camera lens, 6 elements, 3.64 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.64 / 2.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.14, None),  # 1: stop
    (1.993, 0.4, (1.544, 55.9)),
    (7.299, 0.08, None),
    (12.573, 0.387, (1.544, 55.9)),
    (-3.862, 0.05, None),  # 5
    (5.844, 0.24, (1.66, 20.4)),
    (2.041, 0.442, None),
    (34.452, 0.346, (1.583, 30.2)),
    (88.957, 0.404, None),
    (-96.971, 0.537, (1.544, 55.9)),  # 10
    (-1.264, 0.161, None),
    (-19.641, 0.58, (1.544, 55.9)),
    (1.051, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.362, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.7676, -2.3303e-02, -2.1029e-02, -7.2917e-02, 4.7624e-02, -4.7687e-03, 4.0362e-03, 0.0),
    3: (41.365, -1.4152e-01, -2.1231e-02, 1.5744e-01, -1.9157e-01, 3.0087e-01, -2.0278e-01, 0.0),
    4: (-40.466, -7.7861e-02, 3.4944e-02, 1.9389e-01, -1.3714e-01, 1.451e-01, -1.3147e-01, 0.0),
    5: (-64.965, -6.9569e-02, -3.5328e-02, 2.3263e-01, -5.0542e-01, 5.5354e-01, -2.4425e-01, 0.0),
    6: (4.4826, -3.9605e-02, -1.2894e-01, 2.2839e-01, -2.6515e-01, 2.4064e-01, -9.7955e-02, 0.0),
    7: (1.2843, -1.3279e-01, 1.2e-01, -2.121e-01, 2.9793e-01, -2.0723e-01, 6.1362e-02, 0.0),
    8: (0.2, -1.1437e-01, -1.4765e-01, 4.2302e-01, -6.3705e-01, 4.5648e-01, -1.2291e-01, 0.0),
    9: (20.0, -9.3368e-02, -1.82e-01, 2.5228e-01, -1.679e-01, 1.9713e-02, 3.0755e-02, -8.4157e-03),
    10: (-1.0001, 1.5437e-01, -2.1261e-01, 1.198e-01, -4.7933e-02, 1.0965e-02, -5.067e-04, -1.2874e-04),
    11: (-6.3148, 9.2905e-02, -9.1931e-02, 5.0231e-03, 2.1835e-02, -8.7235e-03, 1.2469e-03, -6.0136e-05),
    12: (90.0, -1.141e-01, -7.5689e-02, 7.5124e-02, -1.3047e-02, -2.9724e-03, 1.1954e-03, -1.0703e-04),
    13: (-6.1361, -9.3815e-02, 4.0481e-02, -1.3111e-02, 3.0547e-03, -5.0462e-04, 5.0175e-05, -2.1647e-06),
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
