"""Zoom lens, 12 elements, 14.55 to 140.01 mm, f/3.6 to 4.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.73  # no value depends on it

POSITIONS = {  # d5, d13, d16, d18, d23
    1: (0.778, 23.682, 7.181, 12.118, 28.650302),
    2: (22.603, 6.989, 13.277, 3.325, 50.382984),
    3: (45.158, 0.1, 21.412, 0.1, 50.957893),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.1577e-05, 2.5463e-08, 8.1116e-11, 0.0),
    8: (0.0, -4.4549e-06, -9.637e-08, -1.2314e-09, 1.2357e-11),
    15: (0.0, -2.7369e-05, 1.2966e-08, 4.7574e-10, -4.451e-12),
    22: (0.0, 1.0579e-05, 1.8428e-08, 3.1382e-10, -1.4942e-13),
    23: (0.0, 1.6674e-05, 1.5129e-08, 4.1935e-10, 0.0),
}  # fmt: skip


def rows(d5, d13, d16, d18, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (96.148, 1.5, 1.84666),  # 1
        (58.919, 8.6, 1.603),
        (-485.689, 0.1, None),
        (51.466, 5.0, 1.497),
        (154.194, d5, None),  # 5
        (181.666, 0.85, 1.801),
        (17.71, 5.989, None),
        (-35.508, 0.85, 1.67003),
        (19.375, 0.1, None),
        (19.051, 4.7, 1.84666),  # 10
        (-46.161, 1.83, None),
        (-17.851, 0.75, 1.741),
        (-234.238, d13, None),
        (0.0, 1.021, None),
        (27.177, 3.75, 1.48749),  # 15
        (-27.602, d16, None),
        (-50.167, 0.65, 1.7725),
        (131.563, d18, None),
        (94.372, 4.115, 1.497),
        (-15.23, 0.6, 1.80518),  # 20
        (-23.459, 10.508, None),
        (43.472, 5.483, 1.60311),
        (-511.216, d23, None),  # 23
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
