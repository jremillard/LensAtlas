"""Zoom lens, 12 elements, 28.978 to 135.27 mm, f/4.679 to 7.184. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d19, d23
    1: (0.913, 19.409, 10.889, 41.133),
    2: (17.004, 9.096, 5.778, 58.997),
    3: (33.38, 1.088, 2.912, 73.225),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -1.8371e-07, 1.6169e-08, 6.8133e-10, -5.755e-13),
    22: (0.0, -3.6801e-05, -9.3799e-08, 4.3307e-10, -2.3714e-12),
}  # fmt: skip


def rows(d5, d12, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (142.216, 2.7, 1.80518),  # 1
        (60.186, 6.5, 1.48749),
        (-337.896, 0.2, None),
        (46.151, 4.65, 1.713),
        (138.514, d5, None),  # 5
        (101.25, 1.6, 1.7725),
        (14.925, 0.08, 1.5254),
        (15.139, 6.136, None),
        (-26.169, 1.6, 1.72916),
        (42.175, 0.2, None),  # 10
        (32.65, 2.9, 1.80809),
        (-126.198, d12, None),
        (0.0, 1.0, None),
        (39.506, 2.8, 1.48749),
        (-65.213, 0.2, None),  # 15
        (32.094, 2.8, 1.48749),
        (-120.62, 3.038, None),
        (-34.953, 1.54, 1.84666),
        (-234.122, d19, None),
        (27.111, 5.2, 1.51633),  # 20
        (-33.298, 4.677, None),
        (-156.822, 1.7, 1.75512),
        (46.336, d23, None),  # 23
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
