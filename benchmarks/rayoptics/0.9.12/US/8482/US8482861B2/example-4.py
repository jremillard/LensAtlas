"""Zoom lens, 8 elements, 3.71 to 14.13 mm, f/2.88 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.19  # no value depends on it

POSITIONS = {  # d4, d10, d12, d15
    1: (17.38, 2.0, 1.5, 2.6),
    2: (3.96, 3.94, 3.83, 4.06),
    3: (0.9, 6.1, 7.24, 4.24),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.46073, 0.000574124, 5.48212e-06, -1.34323e-07, 3.23343e-09),
    3: (-1.07357, 8.16609e-05, 2.25689e-06, -4.23622e-08, 1.25421e-09),
    5: (-0.145216, -0.000405052, -6.18216e-06, -2.26778e-06, 4.37029e-08),
    9: (0.0, 0.000142078, 0.000150416, -3.82692e-05, 7.60454e-06),
    12: (0.0, 0.000754748, -4.37354e-05, 5.4861e-06, -4.29401e-07),
    13: (0.0, -5.13982e-05, 6.60773e-06, -3.18319e-07, 4.87274e-09),
}  # fmt: skip


def rows(d4, d10, d12, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (99.466, 1.05, 1.864),  # 1
        (5.44, 2.88, None),
        (14.709, 1.5, 2.14352),
        (27.425, d4, None),
        (4.618, 1.56, 1.73077),  # 5
        (17.334, 0.3, None),
        (9.369, 0.8, 1.84666),
        (3.609, 0.3, None),
        (5.716, 1.03, 1.59201),
        (-19.24, d10, None),  # 10
        (446.813, 0.8, 1.68893),
        (10.425, d12, None),
        (26.911, 1.8, 1.7725),
        (-12.058, 0.6, 1.69895),
        (-15.67, d15, None),  # 15
        (0.0, 0.3, 1.51633),
        (0.0, 0.62, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.48, None),  # 19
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
