"""Zoom projection lens, 12 elements, 15.97 to 30.92 mm, f/2.29 to 3.37. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d7, d9, d20, d24
    1: (2.3, 28.25, 34.0, 0.4949302),
    2: (2.41, 12.26, 43.82, 0.4836106),
    3: (2.38, 1.0, 57.62, 0.4650598),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.747675, 3.60168e-05, -8.5436e-08, 1.58893e-09, -1.0379e-11, 3.56633e-14),
    15: (5.17581, 2.64595e-05, 2.12429e-08, -1.72371e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d9, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (42.449, 2.0, 1.8061),  # 1
        (13.821, 6.04, None),
        (-31.894, 6.5, 1.741),
        (23.531, 4.45, 1.8061),
        (-47.089, 2.55, None),  # 5
        (-13.192, 1.4, 1.8042),
        (-22.765, d7, None),
        (1544.698, 5.22, 1.51742),
        (-35.378, d9, None),
        (22.982, 6.92, 1.497),  # 10
        (-54.549, 0.22, None),
        (68.351, 1.85, 1.497),
        (117.898, 4.76, None),
        (-29.363, 4.0, 1.8061),
        (-76.217, 5.76, None),  # 15
        (-159.978, 3.96, 1.51742),
        (-23.848, 0.2, None),
        (-1133.24, 1.4, 1.8061),
        (20.009, 6.96, 1.497),
        (-40.383, d20, None),  # 20
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.66, None),
        (0.0, 3.0, 1.48745),
        (0.0, d24, None),  # 24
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
