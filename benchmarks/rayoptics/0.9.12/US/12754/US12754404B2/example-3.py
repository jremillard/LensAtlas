"""Zoom lens, 25 elements, 26 to 247.51 mm, f/2.73 to 3.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d20, d23, d28
    1: (0.92, 54.06, 1.0, 4.89),
    2: (33.91, 5.12, 17.97, 3.86),
    3: (51.67, 2.14, 1.24, 5.82),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-14.4366, -6.38487e-07, 2.23141e-10, -8.29959e-14, 2.34467e-17, -3.26387e-21),
    20: (56.5086, -9.6829e-06, -4.72454e-09, -2.50862e-11, 6.72799e-14, -2.24784e-16),
    24: (-1.26445, -2.06118e-06, 6.46308e-10, 7.85246e-13, -4.37839e-15, 5.11375e-18),
}  # fmt: skip


def rows(d13, d20, d23, d28):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (-166.391, 2.8, 1.74951),  # 1
        (149.078, 1.54, None),
        (151.637, 5.42, 1.95906),
        (321.568, 3.86, None),
        (642.689, 11.47, 1.60311),  # 5
        (-136.804, 8.78, None),
        (152.251, 2.5, 1.84666),
        (80.7, 10.08, 1.43875),
        (513.453, 6.13, None),
        (124.656, 10.5, 1.43387),  # 10
        (-271.138, 0.2, None),
        (68.071, 9.74, 1.59522),
        (343.602, d13, None),
        (159.046, 0.95, 1.755),
        (17.677, 7.57, None),  # 15
        (-31.69, 0.75, 1.497),
        (73.636, 5.82, 1.8),
        (-25.391, 0.93, None),
        (-21.647, 1.2, 1.76385),
        (-264.193, d20, None),  # 20
        (-68.095, 4.14, 1.8081),
        (-32.517, 1.1, 1.90525),
        (-141.98, d23, None),
        (58.534, 8.71, 1.7725),
        (-74.409, 0.2, None),  # 25
        (144.197, 1.1, 1.85478),
        (37.922, 6.7, 1.497),
        (-386.229, d28, None),
        (0.0, 2.0, None),
        (173.968, 6.15, 1.76182),  # 30
        (-59.546, 0.9, 2.001),
        (266.573, 1.45, None),
        (251.609, 2.39, 1.76182),
        (-4630.633, 43.16, None),
        (84.841, 7.35, 1.497),  # 35
        (-49.395, 5.13, None),
        (-180.037, 7.28, 1.84666),
        (-27.531, 0.9, 2.001),
        (-521.544, 0.2, None),
        (52.173, 9.23, 1.6398),  # 40
        (-33.148, 1.0, 1.95375),
        (38.16, 0.87, None),
        (33.646, 8.5, 1.51742),
        (-99.045, 43.71, None),  # 44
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
