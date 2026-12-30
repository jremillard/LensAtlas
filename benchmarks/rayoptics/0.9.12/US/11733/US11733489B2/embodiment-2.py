"""Infrared lens with one glass and four plastic lenses, 5 elements, 4.35 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.55824, -0.0092834, -0.00090986, 6.4154e-05, -3.9624e-06, -1.0785e-07, 2.0235e-08, -3.1521e-09),
    2: (-0.78883, 0.00075723, 4.399e-05, -0.00059174, 0.00045262, -6.251e-05, -5.3664e-06, 2.4525e-06),
    4: (5.0117, 0.0011268, -0.01561, 0.016454, -0.011033, 0.0038599, -0.00066538, 3.7018e-05),
    5: (-0.68544, 0.044654, -0.024191, 0.009684, -0.0028098, 0.0003609, 1.6336e-05, -8.31e-06),
    6: (32.919, -0.012536, -0.0033253, 0.0035342, -0.0019882, 0.00058915, -8.8271e-05, 4.7717e-06),
    7: (-3.743, -0.030277, 0.018064, -0.0061945, 0.00078379, 0.00021886, -8.4886e-05, 8.0818e-06),
    10: (44.191, -0.037034, 0.0035902, -0.0003619, 0.00011134, 2.8361e-06, -3.5154e-06, 2.0937e-07),
    11: (7.9456, -0.024001, 0.0043152, -0.00017107, -3.8276e-05, 2.2343e-05, -4.2263e-06, 2.5103e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.213, 0.735, 1.5275),  # 1
    (1.22, 3.176, None),
    (0.0, -0.062, None),
    (5.198, 1.472, 1.5275),
    (-2.312, 0.151, None),  # 5
    (11.671, 0.887, 1.6227),
    (1.965, 0.35, None),
    (7.05, 1.687, 1.7187),
    (-4.152, 0.04, None),
    (-19.718, 0.61, 1.6227),  # 10
    (14.493, 0.873, None),
    (0.0, 0.7, 1.51),
    (0.0, 2.35, None),  # 13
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
