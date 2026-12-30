"""Zoom lens, 14 elements, 3.985 to 90.862 mm, f/1.65 to 3.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.2  # no value depends on it

POSITIONS = {  # d7, d14, d15, d22, d25
    1: (0.95, 54.665, 14.4, 4.895, 1.921),
    2: (33.883, 21.732, 4.803, 8.714, 7.699),
    3: (52.468, 3.147, 3.9, 8.546, 8.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 2.68992e-05, -1.78159e-07, 3.0748e-10, 0.0),
    9: (0.0, 3.64203e-05, 1.53703e-07, 8.80948e-10, -5.55546e-11),
    12: (0.0, 1.58044e-05, -2.84749e-08, -1.62768e-09, 1.0489e-11),
    16: (0.0, -2.34188e-05, 1.72079e-08, 0.0, 0.0),
    17: (0.0, -1.49117e-05, 1.25473e-07, 0.0, 0.0),
    20: (0.0, -2.8862e-05, 0.0, 0.0, 0.0),
    23: (0.0, -2.74631e-06, -2.65136e-08, 2.0574e-09, -2.36304e-11),
}  # fmt: skip


def rows(d7, d14, d15, d22, d25):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (157.744, 1.6, 1.90366),  # 1
        (57.0, 9.4, 1.497),
        (2760.0, 0.15, None),
        (62.081, 7.097, 1.59282),
        (493.391, 0.15, None),  # 5
        (69.988, 3.934, 1.8042),
        (157.174, d7, None),
        (180.409, 1.2, 1.88202),
        (11.619, 7.12, None),
        (-23.0, 0.6, 1.881),  # 10
        (190.368, 0.5, None),
        (63.5, 3.7, 1.92286),
        (-23.011, 0.6, 1.7725),
        (-217.57, d14, None),
        (0.0, d15, None),  # 15
        (14.94, 2.7, 1.68893),
        (33.101, 5.7, None),
        (32.427, 0.58, 1.92119),
        (15.5, 1.5, None),
        (19.835, 3.8, 1.4971),  # 20
        (-25.921, 0.7, 1.71736),
        (-42.671, d22, None),
        (23.729, 4.0, 1.4971),
        (-15.297, 0.6, 1.58144),
        (-40.633, d25, None),  # 25
        (0.0, 2.345, 1.5168),
        (0.0, 1.0, None),
        (0.0, 17.2, 1.5168),
        (0.0, 0.53, None),  # 29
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
