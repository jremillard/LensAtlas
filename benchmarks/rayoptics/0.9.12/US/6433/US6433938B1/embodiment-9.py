"""Zoom lens, 13 elements, 28.972 to 135.21 mm, f/4.75 to 7.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d25
    1: (0.9, 17.238, 6.642, 41.521481),
    2: (14.434, 8.57, 2.995, 57.416608),
    3: (26.247, 0.761, 0.819, 71.69622),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, -6.836e-05, -6.8001e-08, -2.5352e-09, 1.6368e-11),
}  # fmt: skip


def rows(d5, d13, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (102.286, 2.7, 1.80518),  # 1
        (44.313, 7.0, 1.48749),
        (-486.799, 0.2, None),
        (38.783, 4.8, 1.65844),
        (189.121, d5, None),  # 5
        (346.854, 1.6, 1.7725),
        (14.581, 4.3, None),
        (-83.457, 1.55, 1.72916),
        (25.335, 0.15, None),
        (20.816, 3.45, 1.84666),  # 10
        (-331.085, 0.9, None),
        (-39.77, 1.3, 1.7725),
        (-966.613, d13, None),
        (0.0, 1.0, None),
        (21.806, 2.8, 1.48749),  # 15
        (-64.815, 0.2, None),
        (38.125, 2.8, 1.48749),
        (-237.613, 0.8, None),
        (-26.123, 1.54, 1.80809),
        (-70.981, d20, None),  # 20
        (36.677, 5.0, 1.51633),
        (-29.757, 3.913, None),
        (-169.606, 0.05, 1.52288),
        (-100.0, 1.65, 1.7859),
        (54.197, d25, None),  # 25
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
