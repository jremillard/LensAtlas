"""Zoom lens, 12 elements, 28.977 to 135.255 mm, f/4.75 to 7.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d24
    1: (0.9, 17.369, 6.776, 41.286547),
    2: (14.473, 8.602, 3.232, 57.26801),
    3: (26.496, 0.752, 0.982, 71.18029),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, -4.5761e-05, -9.7111e-08, -4.845e-12, 1.7769e-13),
}  # fmt: skip


def rows(d5, d13, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (107.238, 2.7, 1.80518),  # 1
        (45.584, 7.0, 1.48749),
        (-375.873, 0.2, None),
        (38.916, 4.8, 1.65844),
        (179.245, d5, None),  # 5
        (384.333, 1.6, 1.7725),
        (14.647, 4.3, None),
        (-85.111, 1.55, 1.72916),
        (25.952, 0.15, None),
        (21.031, 3.45, 1.84666),  # 10
        (-390.555, 0.9, None),
        (-41.249, 1.3, 1.7725),
        (-1572.096, d13, None),
        (0.0, 1.0, None),
        (22.662, 2.8, 1.48749),  # 15
        (-68.646, 0.2, None),
        (32.666, 2.8, 1.48749),
        (-1735.26, 0.8, None),
        (-28.112, 1.54, 1.80809),
        (-83.49, d20, None),  # 20
        (35.586, 5.0, 1.51633),
        (-29.673, 4.045, None),
        (-103.663, 1.7, 1.7859),
        (60.309, d24, None),  # 24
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
