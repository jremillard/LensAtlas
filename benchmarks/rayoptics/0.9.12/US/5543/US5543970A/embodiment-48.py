"""Zoom lens, 8 elements, 6.7 to 37.9 mm, f/2.06 to 2.249. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.34  # no value depends on it

POSITIONS = {  # d4, d8, d11, d14, d16, d18
    1: (18.969, 1.0, 1.8, 0.4, 5.5, 0.5354212),
    2: (10.088, 9.881, 1.994, 2.239, 3.467, 0.5372343),
    3: (1.5, 18.469, 3.535, 2.664, 1.501, 0.5371179),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -0.00016057, -1.0097e-05, 2.5546e-07, -2.1783e-13, -2.6835e-10),
    11: (0.0, 0.00016513, 1.2668e-06, -8.7748e-08, 3.0906e-09, 8.9845e-13),
    14: (0.0, 0.00030882, 3.5635e-06, -3.3888e-07, -6.6897e-09, -9.9916e-11),
}  # fmt: skip


def rows(d4, d8, d11, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (19.144, 0.8, 1.84666),  # 1
        (13.184, 0.8, None),
        (13.963, 4.5, 1.713),
        (241.859, d4, None),
        (-50.22, 0.9, 1.7725),  # 5
        (5.968, 3.0, None),
        (-133.427, 2.5, 1.84666),
        (-21.558, d8, None),
        (0.0, 1.0, None),
        (14.375, 1.5, 1.60311),  # 10
        (-38.506, d11, None),
        (14.291, 0.9, 1.8335),
        (7.538, 4.0, 1.60311),
        (-11.727, d14, None),
        (100.0, 0.9, 1.7725),  # 15
        (8.771, d16, None),
        (0.0, 5.5, 1.5168),
        (0.0, d18, None),  # 18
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
