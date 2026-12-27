"""US11079570B2/embodiment-7: miniature camera lens, 4 elements, 6.83 mm, f/2.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 15000.0
STOP = 6
EPD = 6.83 / 2.68

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.5, None),  # 1
    (1.482, 0.617, (1.531, 55.9)),
    (1.389, 0.05, None),
    (1.329, 0.458, (1.531, 55.9)),
    (5.268, 0.267, None),  # 5
    (0.0, 0.62, None),  # 6: stop
    (-2.853, 0.199, (1.627, 19.4)),
    (-21.828, 0.378, None),
    (-2.953, 0.28, (1.627, 19.4)),
    (-10.486, 1.0, None),  # 10
    (0.0, 0.21, (1.501, 64.2)),
    (0.0, 1.32, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.1439, 9.6927e-02, 3.4765e-02, -9.1892e-02, 9.0286e-02, -4.7417e-02, 9.0076e-03, 0.0),
    3: (-2.32, -1.5839e+00, 4.1792e+00, -5.1751e+00, 3.4068e+00, -1.1655e+00, 1.6445e-01, 0.0),
    4: (-0.96626, -1.7371e+00, 4.625e+00, -5.8391e+00, 3.8863e+00, -1.3217e+00, 1.8123e-01, 0.0),
    5: (-88.647, -1.4915e-01, 7.1833e-01, -1.2984e+00, 1.1458e+00, -5.1522e-01, 9.3268e-02, 0.0),
    7: (6.6577, 4.0522e-01, -1.2449e+00, 4.6567e+00, -1.867e+01, 4.2474e+01, -4.7702e+01, 2.0841e+01),
    8: (47.217, 2.9243e-01, 1.0717e+00, -9.136e+00, 2.3195e+01, -2.7798e+01, 1.2627e+01, 7.2893e-02),
    9: (-6.1867, 2.3816e-01, -4.5978e+00, 3.0972e+01, -1.2654e+02, 2.8562e+02, -3.3529e+02, 1.5744e+02),
    10: (-57.034, -1.7365e-01, 7.2644e-01, -3.9395e+00, 9.619e+00, -1.2684e+01, 8.5017e+00, -2.2344e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
