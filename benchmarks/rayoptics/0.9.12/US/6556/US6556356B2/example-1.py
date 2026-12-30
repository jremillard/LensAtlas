"""Zoom lens, 15 elements, 28.8 to 194 mm, f/3.58 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d16, d23, d30
    1: (2.0586, 22.248, 7.7369, 40.887045),
    2: (22.0892, 11.0145, 4.4472, 66.282946),
    3: (40.246, 2.047, 3.292, 79.344928),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (2.8712, 8.6815e-06, -9.5216e-09, 1.9337e-12, 9.5983e-14),
    24: (-2.4917, -1.3756e-05, 2.3631e-08, 2.8851e-11, 5.3872e-14),
}  # fmt: skip


def rows(d7, d16, d23, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (0.0, 3.0, 1.5168),  # 1
        (0.0, 3.87, None),
        (101.3524, 2.0, 1.84666),
        (55.1234, 7.95, 1.603),
        (514.0711, 0.15, None),  # 5
        (53.8816, 5.55, 1.713),
        (188.8507, d7, None),
        (179.2215, 0.12, 1.5202),
        (96.46, 1.0, 1.8042),
        (16.1199, 6.9, None),  # 10
        (-39.5311, 0.9, 1.788),
        (66.0766, 0.2, None),
        (36.022, 4.35, 1.84666),
        (-42.4032, 1.3, None),
        (-24.4705, 0.9, 1.755),  # 15
        (-265.9233, d16, None),
        (0.0, 1.0, None),
        (32.3451, 2.85, 1.62299),
        (-274.7066, 0.1, None),
        (26.3218, 4.75, 1.497),  # 20
        (-34.1071, 0.4, None),
        (-29.4561, 0.9, 1.834),
        (100.0, d23, None),
        (41.6895, 4.1, 1.56384),
        (-30.6077, 2.35, None),  # 25
        (44.5284, 2.0, 1.76182),
        (24.4366, 3.15, None),
        (42887.624, 6.05, 1.59551),
        (-12.0534, 1.1, 1.83481),
        (-60.8453, d30, None),  # 30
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
