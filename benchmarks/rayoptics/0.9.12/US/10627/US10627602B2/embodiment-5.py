"""US10627602B2/embodiment-5: miniature camera lens, 6 elements, 3.32 mm, f/1.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.32 / 1.92

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.225, 0.413, (1.544, 55.9)),  # 1
    (8.679, 0.011, None),
    (0.0, 0.039, None),  # 3: stop
    (2.994, 0.24, (1.544, 55.9)),
    (3.035, 0.319, None),  # 5
    (22.218, 0.645, (1.544, 55.9)),
    (-4.628, 0.209, None),
    (-0.973, 0.315, (1.639, 23.3)),
    (-1.19, 0.05, None),
    (11.883, 0.722, (1.544, 55.9)),  # 10
    (-5.205, 0.05, None),
    (3.356, 0.916, (1.671, 19.5)),
    (1.526, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.456, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.6521, -8.2197e-03, 8.4548e-02, -2.4841e-01, 3.4131e-01, -2.613e-01, 4.9541e-02, 0.0),
    2: (-82.696, -1.3762e-01, 6.2497e-01, -1.747e+00, 2.5993e+00, -2.2792e+00, 8.5656e-01, 0.0),
    4: (-90.0, 1.7273e-01, -3.9632e-01, 9.3582e-01, -1.811e+00, 1.7057e+00, -6.3606e-01, 0.0),
    5: (-6.083, -7.8304e-02, 1.9933e-01, -3.4717e-01, 2.4951e-01, -6.1876e-02, -6.3511e-03, 0.0),
    6: (-90.0, -9.896e-02, -6.0467e-02, 1.3624e-01, -2.3275e-01, 1.0687e-01, 0.0, 0.0),
    7: (10.509, -1.379e-01, -2.549e-02, -7.3255e-02, 7.3116e-02, -1.8483e-02, 1.5074e-03, 0.0),
    8: (-2.0039, -5.0852e-02, -2.7076e-01, 1.2037e+00, -2.1088e+00, 1.8514e+00, -7.8725e-01, 1.2968e-01),
    9: (-3.0454, 7.2905e-02, -4.0765e-01, 9.009e-01, -9.2959e-01, 4.9934e-01, -1.3098e-01, 1.3107e-02),
    10: (-11.964, 1.9257e-01, -3.0275e-01, 2.5511e-01, -1.4159e-01, 4.4385e-02, -6.9142e-03, 4.1233e-04),
    11: (-1.4435, 2.2879e-01, -1.9422e-01, 9.5086e-02, -2.9043e-02, 5.0162e-03, -4.4696e-04, 1.601e-05),
    12: (-4.1485, -6.0647e-03, -1.1746e-01, 9.7398e-02, -3.7501e-02, 7.5179e-03, -7.5271e-04, 2.9479e-05),
    13: (-4.8861, -5.3817e-02, 6.0257e-03, 2.8193e-03, -1.2654e-03, 2.0597e-04, -1.5403e-05, 4.3663e-07),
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
