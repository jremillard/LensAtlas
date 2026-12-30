"""Projection lens for a television tube, 139.7 mm, F/1.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 3346.7  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.7467192e-07, -2.9699068e-12, -4.0089825e-16, -2.7906859e-19),
    2: (0.0, 1.5816232e-08, 9.0793432e-12, -5.2194187e-16, -1.7256041e-19),
    3: (0.0, 7.0623531e-07, -9.4976831e-11, 8.7031708e-15, -2.2250881e-19),
    4: (0.0, 4.6334921e-07, -8.9595514e-11, 8.1403418e-15, -3.6618399e-19),
    12: (0.0, -7.9842886e-07, 3.2004929e-11, -1.6768159e-15, -1.1752111e-20),
    13: (0.0, -4.0981541e-07, -1.2683858e-11, 3.6476696e-14, -1.145902e-17),
    14: (0.0, 1.9494254e-07, -1.7830976e-10, 9.2302098e-14, -1.9743393e-17),
    15: (0.0, 1.2820691e-08, -4.9161488e-11, 5.5677252e-15, 4.8079855e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (291.09, 9.0, 1.49217),  # 1
    (-1365.28, 26.75, None),
    (-103.205, 8.0, 1.49217),
    (-116.777, 11.02, None),
    (0.0, 4.5, 1.62408),  # 5
    (121.018, 4.14, None),
    (124.755, 23.5, 1.59143),
    (-828.36, 22.59, None),
    (100.283, 35.0, 1.59143),
    (-165.552, 4.75, 1.81264),  # 10
    (-374.431, 40.06, None),
    (-288.57, 7.0, 1.49217),
    (-177.495, 33.27, None),
    (-60.354, 4.9, 1.49217),
    (1676.65, 5.4, None),  # 15
    (0.0, 6.5, 1.54212),
    (0.0, 4.81, 1.43),
    (0.0, 5.75, 1.57125),
    (0.0, 0.0, None),  # 19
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
