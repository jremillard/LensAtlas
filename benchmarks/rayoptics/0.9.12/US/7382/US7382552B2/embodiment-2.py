"""Zoom lens, 6 elements, 74.7 to 142 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (8.9516, 0.9779, 77.5306),
    2: (31.7698, 0.1, 59.5279),
    3: (44.2687, 7.283, 42.3667),
    4: (51.0, 17.9537, 25.9293),
    5: (54.6467, 29.398, 10.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 5.5239e-07, 1.94218e-11, 2.1561e-13, -1.7571e-16),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (42.8622, 4.4467, 1.676808),  # 1
        (-708.8428, 0.5862, None),
        (35.4807, 3.1865, 1.709598),
        (25.1107, d4, None),
        (-20.0291, 6.3603, 1.75163),  # 5
        (1734.7302, 2.4873, None),
        (-432.9913, 8.7024, 1.565048),
        (-35.7122, 0.1, None),
        (-78.9883, 8.6282, 1.48749),
        (-32.4309, d10, None),  # 10
        (179.6767, 5.6195, 1.602739),
        (-151.5641, d12, None),
        (0.0, 240.0, None),  # 13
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
