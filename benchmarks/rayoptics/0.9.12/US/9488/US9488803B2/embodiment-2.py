"""US9488803B2/embodiment-2: miniature camera lens, 6 elements, 2.88 mm, f/2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.88 / 2.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.333, 0.347, (1.544, 55.9)),  # 1
    (3.939, 0.083, None),
    (0.0, 0.014, None),  # 3: stop
    (2.689, 0.24, (1.64, 23.3)),
    (2.713, 0.178, None),  # 5
    (5.719, 0.618, (1.544, 55.9)),
    (-2.667, 0.278, None),
    (-0.802, 0.327, (1.64, 23.3)),
    (-1.78, 0.04, None),
    (3.039, 0.967, (1.544, 55.9)),  # 10
    (-0.766, 0.054, None),
    (3.038, 0.353, (1.544, 55.9)),
    (0.572, 0.7, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.328, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.1432, 2.4516e-02, 2.249e-01, -4.5625e-01, 1.5998e-01, 9.5445e-01, -1.1811e+00),
    2: (-23.615, -4.5646e-02, 2.7998e-01, -9.2979e-02, -1.2815e+00, 6.6948e-01, -3.4243e-01),
    4: (-3.1613, -3.634e-01, 5.4276e-01, -1.0084e+00, 2.9526e-01, 1.4432e-02, -1.9141e+00),
    5: (-3.104, -3.4957e-01, 2.9498e-01, -1.8866e-01, -5.4625e-01, 6.9967e-01, 1.1117e-01),
    6: (-18.911, -1.5978e-01, 1.9181e-02, 1.482e-02, -1.9173e-01, -1.091e-01, 2.0918e-01),
    7: (3.0, -8.823e-02, -1.6167e-01, 7.9986e-03, -1.404e-02, -7.2931e-03, -2.0349e-02),
    8: (-1.223, 3.0206e-01, -9.2088e-01, 1.1189e+00, -9.2264e-01, 6.1715e-01, -1.7102e-01),
    9: (-2.1117, 1.1349e-01, -2.8585e-01, 3.226e-01, -2.4528e-01, 1.3241e-01, -3.0569e-02),
    10: (-0.20257, -1.634e-01, 1.4228e-01, -9.0979e-02, 1.4952e-02, -1.2856e-04, 3.4923e-04),
    11: (-5.2017, -5.0767e-02, -1.8256e-02, 1.0162e-01, -8.5942e-02, 2.6297e-02, -2.4964e-03),
    12: (-14.581, -1.5511e-01, 3.987e-02, -5.8713e-03, 5.8716e-04, 1.7939e-04, -3.794e-05),
    13: (-4.2152, -8.2194e-02, 2.4293e-02, -6.2126e-03, 1.1026e-03, -1.2273e-04, 6.4882e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
