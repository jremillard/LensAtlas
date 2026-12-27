"""US9557532B2/embodiment-8: miniature camera lens, 6 elements, 3.9 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.9 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.254, None),  # 1: stop
    (1.722, 0.497, (1.535, 55.7)),
    (-18.671, 0.03, None),
    (2.848, 0.24, (1.65, 21.4)),
    (1.538, 0.372, None),  # 5
    (-16.696, 0.329, (1.544, 55.9)),
    (-36.436, 0.091, None),
    (3.603, 0.271, (1.544, 55.9)),
    (14.592, 0.408, None),
    (-1.239, 0.262, (1.64, 23.3)),  # 10
    (-1.439, 0.15, None),
    (1.8, 0.8, (1.535, 55.7)),
    (1.378, 0.7, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.366, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.16336, -2.4585e-04, 7.907e-03, -2.2649e-02, -3.6442e-02, 9.4447e-02, -6.0384e-02, 0.0),
    3: (-90.0, -3.8698e-02, 1.2527e-01, -1.364e-01, 2.22e-02, 4.5977e-02, -3.3085e-02, 0.0),
    4: (-21.53, -6.6054e-02, 1.1286e-01, 5.549e-03, -1.2983e-01, 5.0838e-02, 1.5085e-02, 0.0),
    5: (-4.3738, -1.9218e-02, 1.6914e-02, 1.8424e-01, -2.9126e-01, 1.5108e-01, -1.4103e-02, 0.0),
    6: (-45.828, -2.4224e-03, -4.7136e-02, 1.9554e-02, 2.1194e-02, 1.2735e-03, 0.0, 0.0),
    7: (1.0, -1.2018e-01, -2.54e-02, -1.7427e-03, -1.5484e-02, 2.6262e-03, 0.0, 0.0),
    8: (-39.928, -1.0935e-01, -3.5836e-02, -3.2475e-02, -2.6346e-02, 2.2113e-02, 6.3824e-02, -6.7805e-02),
    9: (-59.565, -6.1765e-02, -3.4996e-02, 1.8631e-02, 1.6854e-02, -6.4661e-03, 2.2635e-04, 0.0),
    10: (-8.4299, -4.768e-02, -3.4077e-02, 9.3254e-02, -4.6401e-02, 4.9445e-03, 2.0119e-03, -1.594e-03),
    11: (-0.59782, 9.5635e-02, -4.0333e-02, 3.1876e-02, 8.9836e-03, -5.4993e-03, -4.0338e-03, 1.4892e-03),
    12: (-17.581, -1.7228e-01, 9.3605e-02, -6.5615e-02, 3.8574e-02, -1.2233e-02, 1.9029e-03, -1.1577e-04),
    13: (-6.9318, -8.0022e-02, 3.1328e-02, -1.3933e-02, 4.4505e-03, -9.0614e-04, 1.0233e-04, -4.8145e-06),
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
