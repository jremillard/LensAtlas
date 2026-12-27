"""US12748284B2/embodiment-5: miniature camera lens, 7 elements, 1.278 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.278 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.0939, 2.0982, (1.776, 49.6)),  # 1
    (4.1147, 2.3215, None),
    (-20.5853, 0.7947, (1.539, 56.5)),
    (2.0847, 2.0949, None),
    (-46.0429, 3.36, (1.657, 21.5)),  # 5
    (-4.4261, 0.5536, None),
    (0.0, 0.3436, None),  # 7: stop
    (4.6393, 1.3275, (1.52, 74.7)),
    (-2.7953, 0.1724, None),
    (11.8275, 0.28, (1.674, 20.4)),  # 10
    (2.165, 0.2068, None),
    (4.1713, 2.6477, (1.539, 56.5)),
    (-2.4277, 0.1, None),
    (-2.4215, 0.87, (1.657, 21.5)),
    (-3.0219, 0.4646, None),  # 15
    (0.0, 0.4, (1.519, 64.2)),
    (0.0, 0.4646, None),
    (0.0, 0.4, (1.519, 64.2)),
    (0.0, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.86206e+00, -4.3711e-01, 1.0665e-01, -1.793e-02),
    4: (0.0, 5.4975e-01, 2.014e-02, -1.869e-02, -3.79e-03),
    5: (0.0, -9.545e-02, -4.39e-03, 2.8e-04, 7.1e-04),
    6: (0.0, 1.181e-02, 1.1e-03, 2.9e-04, -3e-05),
    8: (0.0, -2.869e-02, -8.61e-03, -1.72e-03, -1.8e-04),
    9: (0.0, -6.965e-02, -1.18e-02, -2.61e-03, -1.7e-04),
    10: (0.0, -3.2926e-01, 2.512e-02, 1.42e-03, 3.3e-04),
    11: (0.0, -3.9055e-01, 1.785e-02, -2.56e-03, -2.4e-04),
    12: (0.0, -1.125e-02, -7.34e-03, 2.02e-03, -4.6e-04),
    13: (0.0, 2.0233e-01, 9.528e-02, -2.299e-02, 6.74e-03),
    14: (0.0, 3.1869e-01, -3.614e-02, -2.268e-02, 3.62e-03),
    15: (0.0, 6.7508e-01, -1.4952e-01, 3.161e-02, -1.07e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
# From surface 15, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[14:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
