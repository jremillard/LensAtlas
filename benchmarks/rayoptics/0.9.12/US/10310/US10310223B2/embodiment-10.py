"""US10310223B2/embodiment-10: miniature camera lens, 6 elements, 9.9 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 9.9 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.085, None),  # 1: stop
    (2.829, 1.466, (1.535, 55.8)),
    (91.666, 0.327, None),
    (-9.642, 0.434, (1.639, 23.3)),
    (-4.259, 0.117, None),  # 5
    (-37.487, 0.28, (1.66, 20.4)),
    (3.437, 3.057, None),
    (-30.034, 0.741, (1.639, 23.3)),
    (-8.153, 0.035, None),
    (10.003, 0.341, (1.544, 55.9)),  # 10
    (125.777, 0.181, None),
    (-6.533, 0.35, (1.535, 55.8)),
    (7.759, 0.5, None),
    (0.0, 0.25, (1.517, 64.2)),
    (0.0, 1.419, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.011261, -4.4236e-04, 9.3935e-05, -1.6688e-05, -1.0338e-05, 1.5212e-06, 0.0, 0.0),
    3: (90.0, -3.1533e-03, 3.4924e-03, -1.3452e-03, 2.7691e-04, -2.0885e-05, 0.0, 0.0),
    4: (-87.265, -8.1415e-03, 1.9421e-02, -9.0688e-03, 2.4145e-03, -3.3085e-04, 1.9879e-05, 0.0),
    5: (-21.621, 3.0204e-02, -5.5175e-03, 2.2667e-03, -1.2173e-03, 3.2569e-04, -2.7575e-05, 0.0),
    6: (90.0, 2.4999e-02, -2.2801e-02, 1.0097e-02, -3.2826e-03, 6.8995e-04, -6.3017e-05, 0.0),
    7: (-1.054, -2.4642e-02, 1.0609e-02, -3.5748e-03, 1.0413e-03, -7.7526e-05, 0.0, 0.0),
    8: (-90.0, -2.4599e-03, -1.0512e-03, -5.5244e-04, 1.1862e-04, -1.963e-05, 0.0, 0.0),
    9: (8.4137, -5.155e-02, 3.5086e-02, -1.6058e-02, 4.5382e-03, -7.9934e-04, 7.3368e-05, -2.3356e-06),
    10: (-90.0, -8.0675e-02, 3.3099e-02, -1.1625e-02, 2.2467e-03, -2.3232e-04, 1.2659e-05, -1.8213e-07),
    11: (-90.0, -3.7059e-02, 1.5955e-02, -2.141e-03, -2.7761e-04, 1.388e-04, -1.74e-05, 6.3379e-07),
    12: (5.6752, -4.3222e-02, 3.0988e-02, -7.0067e-03, 9.3171e-04, -7.2415e-05, 2.8029e-06, -2.5627e-08),
    13: (-27.586, -3.5597e-02, 1.2841e-02, -3.11e-03, 4.3647e-04, -2.9532e-05, 1.9478e-06, -1.6909e-07),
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
