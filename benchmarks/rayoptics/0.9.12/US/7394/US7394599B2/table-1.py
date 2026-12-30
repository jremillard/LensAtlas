"""Zoom projection lens, 15 elements, 15.91 to 30.85 mm, f/2.29 to 3.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d13, d25, d29
    1: (1.04, 25.75, 34.0, 0.5017895),
    2: (5.01, 9.34, 46.43, 0.5122575),
    3: (1.05, 1.07, 58.67, 0.5066524),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-106.452, 6.15109e-05, -2.48455e-07, 1.98935e-09, -9.76306e-12, 2.6656e-14),
    20: (-35.3725, 2.63925e-05, 1.93794e-08, -7.54587e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d13, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (195.796, 2.5, 1.5168),  # 1
        (-297.598, d2, None),
        (82.228, 2.0, 1.8047),
        (14.6, 4.91, None),
        (-46.694, 1.8, 1.8042),  # 5
        (22.716, 5.15, 1.69895),
        (-31.102, 2.71, None),
        (-13.082, 4.48, 1.8042),
        (-29.546, 0.2, None),
        (162.756, 4.11, 1.7433),  # 10
        (-25.9, 0.72, None),
        (-21.175, 2.0, 1.51823),
        (-67.454, d13, None),
        (25.745, 5.7, 1.497),
        (-93.495, 0.2, None),  # 15
        (40.174, 3.03, 1.497),
        (135.625, 7.31, None),
        (-29.388, 1.0, 1.8042),
        (23.426, 4.61, 1.60602),
        (-117.124, 0.2, None),  # 20
        (42.562, 5.76, 1.58913),
        (-28.377, 0.2, None),
        (-104.552, 1.2, 1.8042),
        (21.855, 8.5, 1.48749),
        (-27.426, d25, None),  # 25
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.63, None),
        (0.0, 3.0, 1.48745),
        (0.0, d29, None),  # 29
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
