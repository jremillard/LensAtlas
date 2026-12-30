"""Zoom lens, 7 elements, 4.33 to 17.36 mm, f/2.05 to 4.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d12, d14
    1: (16.278, 4.541, 2.122),
    2: (3.822, 12.637, 1.916),
    3: (0.666, 20.446, 1.86),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (6.342814, 0.0001329494, -1.338794e-06, 4.135658e-09),
    2: (-0.382267, -4.932469e-05, 3.352504e-06, -1.314503e-07),
    3: (0.0, 3.3048e-05, 3.411151e-07, 0.0),
    6: (0.305551, -0.0003868266, 2.388153e-06, -7.704624e-07),
    7: (-3620.7644, 8.257634e-05, 3.027387e-06, -6.353223e-07),
    13: (-14.769404, 0.0003627904, -4.113933e-06, 1.422054e-08),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-38.511, 1.564, 1.85),  # 1
        (7.175, 2.458, None),
        (16.123, 1.907, 2.099),
        (40.8, d4, None),
        (0.0, 0.0, None),  # 5
        (7.301, 1.436, 1.85),
        (200.0, 0.1, None),
        (8.144, 1.664, 1.836),
        (-109.835, 0.411, 1.846),
        (4.452, 0.887, None),  # 10
        (-43.761, 1.846, 1.775),
        (-14.64, d12, None),
        (14.23, 2.0, 1.619),
        (-58.568, d14, None),
        (0.0, 0.3, 1.517),  # 15
        (0.0, 0.3, None),
        (0.0, 0.5, 1.517),
        (0.0, 0.6, None),  # 18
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
