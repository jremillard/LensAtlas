"""Zoom lens, 11 elements, 7.52 to 21.28 mm, f/2.47 to 3.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.38  # no value depends on it

POSITIONS = {  # d5, d10, d11, d17, d21, d23
    1: (1.4, 12.06, 4.587, 5.233, 1.0, 3.306813),
    2: (6.54, 6.92, 2.457, 7.363, 1.0, 3.297862),
    3: (11.68, 1.78, 1.148, 8.672, 1.0, 3.269906),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 7.08937e-05, -1.32612e-06, 2.14674e-08, -1.7621e-10),
    12: (-6.55474, 4.66801e-05, -2.36439e-06, -7.24382e-08, 1.6126e-09),
    21: (-0.30272, 0.000244496, -2.97795e-06, 7.52791e-08, -9.97501e-10),
}  # fmt: skip


def rows(d5, d10, d11, d17, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (60.598, 1.4, 1.84666),  # 1
        (26.077, 3.13, 1.7725),
        (238.711, 0.1, None),
        (20.211, 2.28, 1.7725),
        (42.379, d5, None),  # 5
        (160.352, 1.0, 1.8061),
        (6.109, 2.91, None),
        (-13.555, 0.8, 1.60311),
        (8.21, 4.12, 1.834),
        (-25.494, d10, None),  # 10
        (0.0, d11, None),
        (14.529, 1.87, 1.58913),
        (-28.49, 0.31, None),
        (8.088, 2.73, 1.62299),
        (-42.85, 0.11, None),  # 15
        (34.251, 0.8, 1.76182),
        (5.327, d17, None),
        (-9.842, 0.8, 1.69895),
        (-19.759, 0.1, None),
        (15.226, 3.63, 1.58913),  # 20
        (-12.401, d21, None),
        (0.0, 3.332, 1.5168),
        (0.0, d23, None),  # 23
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
