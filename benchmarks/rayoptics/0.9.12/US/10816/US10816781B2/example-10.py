"""Zoom lens, 15 elements, 7.7 to 581.59 mm, f/2.75 to 6.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.39  # no value depends on it

POSITIONS = {  # d7, d15, d16, d23, d25, d28, d30
    1: (1.144, 63.81464, 24.06722, 7.13476, 13.25685, 11.2959, 1.003489),
    2: (93.67035, 15.28327, 2.38004, 21.29766, 12.67442, 38.43652, 1.014298),
    3: (144.51292, 0.57177, 0.23337, 14.87916, 64.04793, 7.88868, 1.035065),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 5.34e-06, -5.13e-08, 1.59e-10, -1.68e-13),
    9: (-0.2565, 4.24e-06, -8.79e-08, -1.7e-11, 6.06e-13),
    17: (0.0559, -1.84e-05, 0.0, 0.0, 0.0),
    18: (0.0, 1.92e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d16, d23, d25, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (299.113, 3.74, 1.8348),  # 1
        (112.365, 12.9, 1.437),
        (7582.022, 0.42, None),
        (132.075, 9.36, 1.4978),
        (631.671, 0.42, None),  # 5
        (129.95, 9.78, 1.4978),
        (1116.862, d7, None),
        (1147.82, 2.29, 1.882),
        (14.801, 9.78, None),
        (-46.021, 1.87, 1.8348),  # 10
        (169.618, 1.04, None),
        (49.381, 5.82, 1.9229),
        (-43.941, 1.04, None),
        (-36.266, 1.66, 1.9108),
        (-220.373, d15, None),  # 15
        (0.0, d16, None),
        (19.853, 4.59, 1.5533),
        (-43.626, 4.59, None),
        (52.966, 0.92, 1.9108),
        (22.035, 3.09, None),  # 20
        (-144.583, 0.92, 1.834),
        (55.31, 4.59, 1.4978),
        (-23.136, d23, None),
        (-6040.775, 1.04, 1.4875),
        (52.947, d25, None),  # 25
        (31.075, 5.2, 1.4875),
        (-37.574, 1.66, 1.9108),
        (-84.589, d28, None),
        (0.0, 2.02, 1.5168),
        (0.0, d30, None),  # 30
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
