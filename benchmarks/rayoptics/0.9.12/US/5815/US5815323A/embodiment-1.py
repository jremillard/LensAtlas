"""Zoom lens, 14 elements, 5.98 to 56.38 mm, f/0.9 to 1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d12, d31
    1: (1.0, 34.29, 3.13, 0.0),
    2: (22.39, 8.48, 7.55, 0.0),
    3: (33.4, 4.2, 0.82, 0.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    28: (0.0, -3.913e-05, -4.109e-07, 4.183e-09, -3.552e-11),
}  # fmt: skip


def rows(d5, d10, d12, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (121.5, 2.0, 1.80518),  # 1
        (44.435, 11.0, 1.60311),
        (-237.774, 0.1, None),
        (46.311, 5.7, 1.7725),
        (206.715, d5, None),  # 5
        (94.86, 1.5, 1.804),
        (15.117, 5.08, None),
        (-19.75, 1.5, 1.7725),
        (15.142, 3.7, 1.84666),
        (-176.7, d10, None),  # 10
        (-25.97, 1.5, 1.72916),
        (-140.152, d12, None),
        (0.0, 0.5, 1.51633),
        (0.0, 1.0, None),
        (0.0, 2.8, None),  # 15
        (116.842, 5.4, 1.6968),
        (-29.25, 0.1, None),
        (29.92, 4.3, 1.48749),
        (0.0, 3.25, None),
        (-27.188, 1.7, 1.84666),  # 20
        (-69.476, 7.59, None),
        (31.342, 4.7, 1.58913),
        (-210.0, 0.1, None),
        (16.16, 4.6, 1.48749),
        (32.648, 4.08, None),  # 25
        (22.419, 1.4, 1.84666),
        (10.0, 1.37, None),
        (13.765, 5.7, 1.66625),
        (-51.786, 5.21, None),
        (0.0, 5.7, 1.49782),  # 30
        (0.0, d31, None),  # 31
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
