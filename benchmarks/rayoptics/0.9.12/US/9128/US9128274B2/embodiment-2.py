"""Zoom lens, 13 elements, 4.59 to 130.1 mm, f/1.63 to 4.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.23  # no value depends on it

POSITIONS = {  # d7, d13, d19, d24
    1: (0.5, 27.54, 8.71, 10.17),
    2: (25.48, 2.55, 9.64, 9.19),
    3: (26.23, 1.8, 15.67, 3.17),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 0.00038, -1.19e-05, 1.44e-07, -6.86e-10),
    13: (0.0, 0.000363, -9.94e-07, 5.08e-08, -1.25e-08),
    15: (0.0, -2.23e-05, 2.08e-07, -1.67e-08, 3.38e-10),
    16: (0.0, 5.21e-05, -3.89e-07, 4.26e-09, 1.27e-10),
    24: (0.0, -7.79e-05, 6.96e-07, 2.99e-09, 0.0),
}  # fmt: skip


def rows(d7, d13, d19, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (79.709, 1.0, 1.903658),  # 1
        (38.958, 7.765, 1.496997),
        (-308.65, 0.15, None),
        (36.183, 5.116, 1.496997),
        (200.72, 0.15, None),  # 5
        (26.056, 4.089, 1.496997),
        (64.577, d7, None),
        (70.377, 0.5, 1.882023),
        (6.028, 4.025, None),
        (-14.102, 0.5, 1.7725),  # 10
        (24.431, 0.15, None),
        (15.633, 2.048, 2.0017),
        (-417.451, d13, None),
        (0.0, 0.4, None),
        (11.599, 2.84, 1.8061),  # 15
        (-122.663, 0.1, None),
        (10.129, 2.685, 1.496997),
        (-171.11, 0.45, 1.903658),
        (7.523, d19, None),
        (14.606, 2.737, 1.58913),  # 20
        (-7.622, 0.5, 1.850249),
        (-93.531, 0.15, None),
        (-129.147, 2.0, 1.834805),
        (-13.489, d24, None),
        (0.0, 1.3, 1.516798),  # 25
        (0.0, 0.5, None),  # 26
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
