"""Zoom projection lens, 15 elements, 15.91 to 30.85 mm, f/2.29 to 3.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d12, d24, d28
    1: (1.04, 25.84, 34.0, 0.4802838),
    2: (5.07, 9.41, 46.41, 0.5017852),
    3: (1.04, 1.07, 58.78, 0.4656918),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-79.6562, 6.48558e-05, -2.60113e-07, 2.19632e-09, -1.14247e-11, 3.39302e-14),
    19: (-52.4383, 2.49838e-05, 3.99391e-08, -6.17801e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d12, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (186.942, 2.5, 1.5168),  # 1
        (-260.15, d2, None),
        (74.34, 2.05, 1.8061),
        (13.713, 6.28, None),
        (-25.573, 1.8, 1.58913),  # 5
        (60.291, 4.15, 1.7552),
        (-35.037, 2.2, None),
        (-12.763, 3.8, 1.8061),
        (-23.458, 0.2, None),
        (174.427, 5.18, 1.70154),  # 10
        (-17.641, 1.8, 1.8042),
        (-56.152, d12, None),
        (25.047, 5.91, 1.497),
        (-84.177, 0.2, None),
        (38.621, 2.5, 1.497),  # 15
        (72.814, 7.5, None),
        (-29.912, 1.01, 1.7725),
        (24.376, 4.55, 1.60602),
        (-99.864, 0.2, None),
        (36.053, 6.22, 1.48749),  # 20
        (-26.799, 0.2, None),
        (-104.655, 1.2, 1.7859),
        (21.559, 8.23, 1.48749),
        (-27.531, d24, None),
        (-100.0, 3.0, 1.7725),  # 25
        (-44.0, 0.63, None),
        (0.0, 3.0, 1.48745),
        (0.0, d28, None),  # 28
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
