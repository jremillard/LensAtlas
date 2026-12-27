"""US8649115B2/embodiment-7: miniature camera lens, 5 elements, 3.02 mm, f/2.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.02 / 2.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (3.702, 0.59, (1.535, 56.3)),
    (-1.919, 0.404, None),
    (-1.386, 0.24, (1.633, 23.4)),
    (-8.025, 0.07, None),  # 5
    (-4.29, 0.24, (1.65, 21.4)),
    (-3.408, 0.104, None),
    (-2.328, 0.6, (1.535, 56.3)),
    (-0.785, 0.447, None),
    (3.476, 0.35, (1.535, 56.3)),  # 10
    (0.916, 0.7, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.353, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-34.783, -6.5018e-02, -2.5112e-01, -2.3628e-02, -6.6835e-01, 3.3207e-02, -7.8812e-02),
    3: (-5.2423, -3.2485e-01, -1.3937e-01, 1.7555e-01, -1.142e-01, -2.945e-01, 1.4813e-01),
    4: (-1.2833, -4.2437e-01, -1.83e-01, 1.1049e+00, -1.3283e+00, 1.2851e+00, -3.2518e-01),
    5: (-12.922, -1.4292e-01, -4.6335e-01, 5.469e-01, -6.159e-01, 2.195e-01, 0.0),
    6: (-50.0, -7.5976e-02, -1.6007e-01, -1.9064e-01, 4.2981e-01, -2.3125e-01, 1.74e-01),
    7: (-1.0449, 1.6108e-02, -7.3457e-02, 1.4422e-01, -4.9659e-02, -1.5769e-02, 3.0163e-02),
    8: (2.4968, 1.1374e-01, 1.0007e-01, -2.4636e-01, 2.7039e-01, -1.3323e-01, -4.1236e-03),
    9: (-2.6593, -1.8035e-01, 2.5676e-01, -1.5141e-01, 6.2621e-02, -1.5146e-04, 6.2244e-06),
    10: (-3.2353, -6.5796e-02, 1.1605e-02, 1.1083e-04, -3.6823e-05, -5.0643e-05, 8.7059e-06),
    11: (-4.4179, -7.1162e-02, 2.7415e-02, -9.1887e-03, 1.9153e-03, -2.0725e-04, 0.0),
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
