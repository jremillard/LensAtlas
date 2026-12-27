"""US10782505B2/embodiment-1: miniature camera lens, 6 elements, 6.54 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.54 / 2.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.583, None),  # 1: stop
    (1.722, 0.639, (1.545, 56)),
    (5.317, 0.061, None),
    (5.139, 0.426, (1.545, 56)),
    (73.075, 0.044, None),  # 5
    (5.92, 0.221, (1.669, 19.5)),
    (2.521, 1.384, None),
    (-5.907, 0.233, (1.544, 56)),
    (25.053, 0.696, None),
    (-6.926, 0.608, (1.639, 23.2)),  # 10
    (-2.13, 0.04, None),
    (-2.024, 0.278, (1.544, 56)),
    (-28.74, 0.278, None),
    (0.0, 0.102, (1.517, 64.2)),
    (0.0, 0.795, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.39167, 5.3172e-03, 1.1249e-03, -2.8985e-03, 3.6127e-03, -1.581e-03, 0.0, 0.0),
    3: (-0.19502, -1.8213e-04, -1.7289e-04, -6.2382e-05, 4.4628e-05, 0.0, 0.0, 0.0),
    4: (0.1617, 1.8138e-04, 1.8089e-04, 7.5868e-05, -2.0755e-05, 0.0, 0.0, 0.0),
    5: (90.0, -1.8491e-01, 4.5454e-01, -5.1764e-01, 3.0953e-01, -9.6918e-02, 1.2553e-02, 0.0),
    6: (-61.72, -1.9086e-01, 5.5173e-01, -6.3093e-01, 3.7753e-01, -1.1486e-01, 1.4912e-02, 0.0),
    7: (-35.82, 1.8736e-01, -1.8729e-01, 3.1704e-01, -2.8617e-01, 1.141e-01, 0.0, 0.0),
    8: (2.6611, 3.6353e-03, -2.5404e-02, 9.4959e-02, -1.7075e-01, 1.085e-01, -2.8234e-02, 0.0),
    9: (67.33, 5.0613e-02, 7.5832e-03, 4.4749e-02, -6.8084e-02, 3.1946e-02, -5.3369e-03, 0.0),
    10: (17.632, -1.6355e-02, -1.1992e-03, -1.324e-02, 8.2745e-03, 1.9445e-03, -1.137e-03, 0.0),
    11: (-0.35558, 1.0582e-01, -1.8018e-01, 1.4083e-01, -6.3791e-02, 1.6901e-02, -1.9389e-03, 0.0),
    12: (-8.0952, 1.5898e-02, -1.3032e-01, 1.4449e-01, -7.127e-02, 1.8794e-02, -2.5836e-03, 1.4597e-04),
    13: (-26.636, -4.1711e-02, 1.1326e-02, 5.6157e-03, -7.3422e-03, 2.8534e-03, -5.3028e-04, 4.0414e-05),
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
