"""US10073249B2/embodiment-7: miniature camera lens, 6 elements, 5.19 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.19 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-4.251, 0.302, (1.66, 20.4)),  # 1
    (-5.722, 0.05, None),
    (2.271, 1.0, (1.535, 55.8)),
    (5.181, 0.229, None),
    (0.0, 0.05, None),  # 5: stop
    (2.1, 0.353, (1.639, 23.3)),
    (2.223, 0.817, None),
    (94.726, 1.1, (1.535, 55.8)),
    (-5.03, 0.143, None),
    (-7.511, 0.471, (1.583, 30.2)),  # 10
    (-4.098, 0.942, None),
    (-35.494, 0.287, (1.535, 55.8)),
    (2.436, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.388, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-15.513, 1.2375e-02, 5.4171e-04, -1.1858e-04, 7.866e-06, 0.0, 0.0, 0.0),
    2: (-30.0, 1.7168e-02, 8.5033e-04, -6.257e-05, 1.7132e-05, 0.0, 0.0, 0.0),
    3: (-0.45588, 1.1552e-03, 5.0807e-03, -3.5973e-03, 2.3909e-03, -7.5805e-04, 1.0785e-04, 0.0),
    4: (3.1527, -4.6057e-02, 1.8612e-02, -4.3537e-03, -7.5425e-04, 8.7378e-04, -1.6659e-04, 0.0),
    6: (0.16729, -6.0873e-02, 1.9233e-03, -6.3814e-03, 3.0392e-03, -4.6462e-04, -1.1058e-04, 0.0),
    7: (-0.49914, -1.581e-02, -1.2193e-02, 2.6843e-03, 2.7315e-03, -1.5332e-03, 2.9965e-04, 0.0),
    8: (-30.0, -9.2995e-03, -2.7473e-03, 3.1623e-03, -1.6321e-03, 5.6134e-05, 1.4394e-04, -2.2524e-05),
    9: (2.1193, -6.7503e-02, 1.2206e-02, 2.1228e-03, -1.5878e-03, 5.8249e-05, 3.4569e-05, 0.0),
    10: (4.0155, -5.2615e-02, 1.4582e-03, 6.6661e-03, -4.0043e-03, 9.4726e-04, -1.4444e-04, 1.3814e-05),
    11: (-30.0, -1.7555e-02, 1.3101e-02, -6.3514e-03, 1.7029e-03, -2.3307e-04, 1.4636e-05, -2.9797e-07),
    12: (-30.0, -8.5975e-02, 3.4216e-02, -1.0057e-02, 2.0552e-03, -2.485e-04, 1.5898e-05, -4.1736e-07),
    13: (-10.134, -4.0992e-02, 1.1663e-02, -2.6628e-03, 3.8479e-04, -3.5795e-05, 2.0214e-06, -5.1e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
