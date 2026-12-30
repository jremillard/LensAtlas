"""Zoom lens, 16 elements, 10.51 to 107.0901 mm, f/3.33 to 6.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.53  # no value depends on it

POSITIONS = {  # d5, d13, d21, d29, d35
    1: (1.3, 22.0577, 5.3362, 7.6, 0.49512),
    2: (11.832, 8.9668, 2.9509, 24.332, 0.294325),
    3: (26.2252, 3.1414, 1.1997, 43.6528, 0.478656),
    4: (32.8603, 1.3, 0.5, 46.1939, 0.474337),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.9989, 0.00013856, -1.6646e-07, 1.1984e-09, -7.3558e-13),
    21: (0.0896, -5.0098e-05, -6.0736e-07, 2.3205e-09, -2.7148e-11),
    23: (10.0, 0.0001811, 6.1551e-07, -8.9609e-09, 1.6146e-10),
}  # fmt: skip


def rows(d5, d13, d21, d29, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (60.0215, 1.2, 1.94594),  # 1
        (45.2509, 4.47, 1.497),
        (-392.3655, 0.5, None),
        (41.9639, 2.69, 1.6516),
        (90.9773, d5, None),  # 5
        (388.0037, 1.0, 1.75512),
        (11.5658, 3.7, None),
        (-74.2552, 0.85, 1.7725),
        (18.6757, 0.1, None),
        (17.4972, 3.87, 1.8081),  # 10
        (-30.1883, 0.45, None),
        (-23.777, 0.85, 1.741),
        (37.0378, d13, None),
        (0.0, 0.5, None),
        (16.843, 2.43, 1.603),  # 15
        (-30.023, 0.3, None),
        (57.5203, 2.3, 1.497),
        (-14.3477, 0.98, 1.883),
        (90.0089, 2.0, None),
        (-10.8094, 1.0, 1.8061),  # 20
        (-13.7395, d21, None),
        (16.8605, 3.5, 1.60602),
        (-29.0777, 0.5, None),
        (18.7461, 2.59, 1.603),
        (-43.0349, 0.81, 1.7725),  # 25
        (12.205, 11.33, None),
        (60.349, 2.43, 1.48749),
        (-33.5339, 0.8, 1.84666),
        (-44.5141, d29, None),
        (0.0, 1.0, 1.5168),  # 30
        (0.0, 1.5, None),
        (0.0, 1.87, 1.5168),
        (0.0, 0.4, None),
        (0.0, 0.7, 1.5168),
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
