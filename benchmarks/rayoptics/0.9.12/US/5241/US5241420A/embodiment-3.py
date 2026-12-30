"""Zoom lens, 16 elements, 36.11 to 131.36 mm, f/4.6 to 5.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d27, d31
    1: (1.95, 17.5, 8.659, 5.4, 37.337303),
    2: (13.281, 8.756, 6.079, 19.19, 37.398389),
    3: (25.438, 1.274, 4.713, 27.917, 37.330783),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    27: (0.0, 1.2548e-05, 4.8371e-09, 2.8292e-10, -1.5268e-12),
}  # fmt: skip


def rows(d5, d14, d21, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (87.4945, 1.94, 1.80518),  # 1
        (50.6883, 5.6, 1.603),
        (-250.1643, 0.15, None),
        (31.7923, 3.9, 1.4565),
        (55.9558, d5, None),  # 5
        (95.7177, 1.1, 1.834),
        (16.1708, 4.242, None),
        (-163.1137, 0.91, 1.8061),
        (44.2051, 0.15, None),
        (25.5672, 3.65, 1.84666),  # 10
        (-27.1032, 0.85, 1.7725),
        (0.0, 0.933, None),
        (-27.5721, 0.85, 1.834),
        (-214.7555, d14, None),
        (0.0, 1.1, None),  # 15
        (33.5325, 2.38, 1.6516),
        (-59.2365, 0.15, None),
        (37.1593, 2.48, 1.48749),
        (-505.7675, 0.545, None),
        (-35.5239, 1.21, 1.80518),  # 20
        (-2596.5798, d21, None),
        (170.5873, 2.36, 1.58313),
        (-38.3502, 3.168, None),
        (-120.1658, 2.47, 1.6968),
        (-29.317, 2.186, None),  # 25
        (-24.7435, 1.0, 1.834),
        (-68.7241, d27, None),
        (-106.5424, 3.2, 1.62374),
        (-60.8491, 2.284, None),
        (-36.1664, 1.43, 1.63854),  # 30
        (-60.5999, d31, None),  # 31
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
