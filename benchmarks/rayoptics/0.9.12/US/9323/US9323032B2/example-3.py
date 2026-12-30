"""Projection zoom lens, 8 elements, 1 to 1.15 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d10, d15, d17
    1: (0.277, 0.247, 0.6198868),
    2: (0.806, 0.129, 0.6199101),
    3: (1.035, 0.07, 0.6203386),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (9.1885, 0.0248683, 1.30403, -1.76482, 1.96229, -2.3108, 1.02141, 1.53877, 0.0153443, -7.30822, 11.9349, -5.34318, -4.67198, 5.72175, -1.6176),
    2: (89.0, 0.0588295, 0.792886, 0.958048, -2.68251, -15.4192, 83.1045, -157.922, 91.2412, 141.964, -304.62, 257.845, -146.943, 75.1502, -23.5592),
    11: (0.0, 0.0, 0.346835, 0.215453, -0.0232842, 0.0816848, -0.143548, -0.543552, -0.923776, -0.71884, 1.30299, 8.96293, -11.5975, -7.32479, 14.3893),
    12: (0.0, 0.0, 0.521342, 0.180259, 0.0859877, 0.397382, 0.216666, -0.91925, -1.86954, -0.610161, 4.19663, 6.20941, -15.8444, 8.51614, 1.8921),
}  # fmt: skip


def rows(d10, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-3.199, 0.159, 1.491),  # 1
        (8.146, 0.315, None),
        (-3.3, 0.063, 1.5163),
        (1.22, 0.81, None),
        (3.251, 0.228, 1.7234),  # 5
        (-3.541, 2.049, None),
        (6.691, 0.056, 1.7552),
        (1.273, 0.006, None),
        (1.287, 0.297, 1.6204),
        (-2.393, d10, None),  # 10
        (-2.974, 0.152, 1.491),
        (-2.651, 0.245, None),
        (-1.649, 0.086, 1.5673),
        (1.455, 0.595, 1.713),
        (-1.322, d15, None),  # 15
        (0.0, 1.336, 1.5163),
        (0.0, d17, None),  # 17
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
