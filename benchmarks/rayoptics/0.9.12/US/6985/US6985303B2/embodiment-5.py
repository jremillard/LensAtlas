"""Zoom lens, 18 elements, 4.46 to 60.6 mm, f/1.66 to 2.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d13, d19, d35
    1: (0.81, 56.18, 2.31, 8.259533),
    2: (22.79, 27.39, 9.13, 8.264316),
    3: (31.86, 8.52, 18.92, 8.29293),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    31: (0.0, -9.5794e-06, 1.178e-07, -7.2785e-10, 8.3737e-12),
}  # fmt: skip


def rows(d6, d13, d19, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (288.49, 1.8, 1.84665),  # 1
        (45.47, 5.32, None),
        (103.06, 6.25, 1.603),
        (-103.06, 0.1, None),
        (40.39, 6.95, 1.7725),  # 5
        (-564.06, d6, None),
        (65.87, 0.8, 1.8348),
        (15.47, 2.7, None),
        (-84.01, 0.8, 1.8348),
        (51.25, 2.03, None),  # 10
        (-21.05, 0.8, 1.8348),
        (11.67, 4.98, 1.80517),
        (-63.2, d13, None),
        (0.0, 2.0, None),
        (-88.23, 7.35, 1.71299),  # 15
        (-13.62, 0.8, 1.84665),
        (-23.8, 0.1, None),
        (37.65, 2.72, 1.816),
        (-387.6, d19, None),
        (-32.34, 0.8, 1.804),  # 20
        (11.48, 5.45, 1.84665),
        (68.06, 8.37, None),
        (-74.57, 3.62, 1.8348),
        (74.57, 1.0, None),
        (23.78, 0.8, 1.8348),  # 25
        (13.86, 8.21, 1.53171),
        (-32.68, 0.11, None),
        (64.57, 1.0, 1.84665),
        (15.95, 5.46, 1.618),
        (-60.55, 0.1, None),  # 30
        (158.8, 3.33, 1.497),
        (-29.86, 0.0, None),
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
