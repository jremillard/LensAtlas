"""Zoom lens, 18 elements, 4.46 to 61.54 mm, f/1.66 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d13, d19, d35
    1: (0.82, 56.54, 2.2, 8.198564),
    2: (22.31, 27.97, 9.27, 8.201135),
    3: (31.2, 8.84, 19.51, 8.200321),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    31: (0.0, -2.1283e-06, 1.412e-07, -2.0977e-10, 9.549e-12),
}  # fmt: skip


def rows(d6, d13, d19, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (328.12, 1.8, 1.8466),  # 1
        (45.56, 4.18, None),
        (99.75, 6.53, 1.603),
        (-99.75, 0.1, None),
        (39.3, 7.19, 1.7725),  # 5
        (-592.56, d6, None),
        (67.41, 0.8, 1.8348),
        (15.63, 2.57, None),
        (-88.1, 0.8, 1.8348),
        (45.87, 2.01, None),  # 10
        (-20.65, 0.8, 1.8348),
        (11.33, 5.29, 1.80517),
        (-62.17, d13, None),
        (0.0, 2.1, None),
        (-65.43, 6.52, 1.71299),  # 15
        (-13.16, 1.04, 1.8466),
        (-23.7, 0.1, None),
        (42.13, 2.92, 1.816),
        (-137.95, d19, None),
        (-33.1, 0.81, 1.804),  # 20
        (11.38, 5.69, 1.8466),
        (85.98, 8.37, None),
        (-70.57, 2.73, 1.8348),
        (70.57, 1.06, None),
        (23.83, 1.02, 1.8348),  # 25
        (12.97, 7.92, 1.56732),
        (-42.96, 0.5, None),
        (57.15, 1.0, 1.8466),
        (13.26, 6.02, 1.62041),
        (-58.36, 0.1, None),  # 30
        (137.67, 3.57, 1.497),
        (-26.33, 0.0, None),
        (0.0, 21.0, 1.70154),
        (0.0, 6.75, 1.51633),
        (0.0, d35, None),  # 35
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
