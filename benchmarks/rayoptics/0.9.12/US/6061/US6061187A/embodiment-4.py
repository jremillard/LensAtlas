"""Zoom lens, 11 elements, 39.506 to 173.006 mm, f/4.6 to 12.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d21
    1: (2.85, 14.9473, 7.708),
    2: (14.97824, 2.6402, 91.007),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-4.34261506, -7.273661305199e-05, 2.361026984804e-07, -8.086363613068e-10),
    17: (-27.81007021, -5.846720309966e-05, 4.539841373181e-07, -1.965565496041e-09),
}  # fmt: skip


def rows(d6, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-32.37, 1.0, 1.835),  # 1
        (428.811, 0.1, None),
        (69.941, 4.0, 1.48749),
        (-29.131, 0.1, None),
        (28.916, 3.56, 1.497),  # 5
        (-1379.189, d6, None),
        (-23.013, 1.82, 1.835),
        (12.671, 3.5, 1.7552),
        (-42.632, 1.21, None),
        (0.0, 0.0, None),  # 10
        (56.635, 6.56, 1.5168),
        (-12.839, 1.16, 1.84666),
        (-33.525, 0.45, None),
        (-714.912, 3.0, 1.62299),
        (-18.07, 1.2, None),  # 15
        (0.0, d16, None),
        (-36.695, 3.12, 1.81474),
        (-13.992, 1.0, 1.497),
        (49.871, 5.07, None),
        (-12.507, 1.2, 1.8042),  # 20
        (-31.129, d21, None),  # 21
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
print(json.dumps(out))
