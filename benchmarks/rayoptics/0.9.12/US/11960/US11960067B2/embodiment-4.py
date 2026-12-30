"""Zoom lens, 6 elements, 13.04 to 26.08 mm, f/2.9 to 4.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.65  # no value depends on it

POSITIONS = {  # d3, d9, d13
    1: (10.4543, 8.67, 3.62),
    2: (8.1743, 9.69, 3.55),
    3: (0.3043, 16.7, 2.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    5: (0.0, 7.0139e-05, 1.9447e-05, -2.9696e-06, 4.72e-07, -3.7949e-08, 1.6375e-09, -2.8454e-11),
    6: (0.0, 0.00047255, 2.9338e-05, -4.9024e-06, 8.6133e-07, -7.6288e-08, 3.6374e-09, -6.9011e-11),
    10: (0.0, -0.00060232, -5.1024e-05, 1.4877e-05, -2.4845e-06, 1.1474e-07, 0.0, 0.0),
    11: (0.0, 0.00034023, -3.181e-05, 9.1801e-06, -1.2078e-06, 4.741e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-16.7574, 4.8626, 1.81),  # 1
        (13.8706, 1.633, 1.93),
        (334.2591, d3, None),
        (0.0, 0.2557, None),
        (8.4193, 3.1774, 1.55),  # 5
        (-38.5249, 0.05, None),
        (8.7678, 1.9386, 1.77),
        (-13.9766, 2.3, 1.73),
        (4.6835, d9, None),
        (-6.9426, 1.3799, 1.68),  # 10
        (-5.1598, 0.5, None),
        (0.0, 0.21, 1.52),
        (0.0, d13, None),  # 13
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
