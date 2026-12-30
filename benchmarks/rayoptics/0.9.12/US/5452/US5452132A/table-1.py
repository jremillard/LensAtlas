"""Projection lens for a television tube, 87.36 mm, F/1.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-7.524222, 2.02799e-06, -2.85342e-09, 9.3992e-13, -1.05716e-16, 3.76524e-21, 6.78344e-25, -2.91819e-28, -1.65835e-32, -3.45738e-35),
    2: (-0.786503, -8.57887e-07, -1.28715e-09, 4.87108e-13, 4.42591e-18, -3.37628e-21, -1.42865e-24, -4.30969e-29, 5.68213e-31, -1.19891e-34),
    3: (-0.658142, 8.4925e-08, 1.38358e-10, 1.82126e-15, -3.84915e-17, -6.0714e-22, -2.10446e-24, 5.6082e-28, 4.69269e-31, 5.82197e-34),
    4: (-0.093021, -1.29114e-07, -4.99466e-11, -4.90575e-15, 9.92677e-18, 1.24225e-21, 5.67155e-25, 1.60732e-28, 3.52458e-31, -2.27794e-35),
    5: (10.238331, -2.8116e-07, -1.53968e-11, 4.47461e-14, 3.35704e-17, 8.89368e-20, -4.33647e-23, -1.37988e-28, 3.18175e-31, -2.47199e-33),
    6: (-11.092525, 8.22777e-07, 3.00587e-10, 6.31957e-14, -1.98053e-17, -7.37706e-20, 9.56694e-23, 4.23034e-26, 2.53309e-30, -2.33626e-32),
    7: (-9.985179, 5.60533e-07, 8.7492e-11, 5.4959e-15, 1.45511e-17, -6.14364e-20, 1.11382e-23, 2.07916e-27, -3.77113e-30, 2.43933e-33),
    8: (-0.167637, -1.28042e-07, 1.55867e-10, -1.02839e-13, -1.39444e-17, 8.26265e-20, -7.25999e-23, -2.07671e-26, 4.45427e-31, -5.25137e-34),
    9: (-0.39, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-0.59, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (61.594, 6.017, 1.492),  # 1
    (60.495, 23.6477, None),
    (62.462, 25.54, 1.517),
    (-140.833, 4.2986, None),
    (-196.949, 5.0, 1.722),  # 5
    (70.203, 1.3936, None),
    (65.339, 18.72, 1.639),
    (-94.176, 46.5736, None),
    (-45.257, 4.1, 1.492),
    (-47.1, 10.094, 1.492),  # 10
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
