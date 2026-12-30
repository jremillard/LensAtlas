"""Zoom lens, 9 elements, 28.5 to 170 mm, f/5.5 to 13.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d13, d17
    1: (2.4, 2.8, 11.88, 8.38),
    2: (3.89, 2.8, 3.4, 48.16413),
    3: (17.26, 0.2, 3.69, 50.036875),
    4: (17.45, 0.2, 1.7, 86.620338),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 8.9824e-05, 3.0461e-07, -1.9363e-09),
    11: (0.0, 9.9853e-05, 8.3508e-07, -1.3106e-08),
    14: (0.0, -1.031e-05, 2.1777e-06, 5.6448e-09),
    15: (0.0, -7.742e-05, 1.7573e-06, 6.1317e-09),
}  # fmt: skip


def rows(d4, d8, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-28.699, 1.0, 1.84666),  # 1
        (-38.452, 0.1, None),
        (32.456, 3.0, 1.497),
        (-61.269, d4, None),
        (-13.527, 0.8, 1.7725),  # 5
        (12.377, 0.21, None),
        (13.83, 2.26, 1.80518),
        (84.388, d8, None),
        (12.136, 1.0, 1.84666),
        (8.529, 3.26, 1.48749),  # 10
        (-34.534, 0.2, None),
        (26.013, 2.29, 1.48749),
        (-21.466, d13, None),
        (-87.88, 2.86, 1.58547),
        (-19.026, 3.11, None),  # 15
        (-9.305, 1.4, 1.72916),
        (378.935, d17, None),  # 17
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
