"""Zoom lens, 9 elements, 5.524 to 15.914 mm, f/2.78 to 4.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.28  # no value depends on it

POSITIONS = {  # d3, d9, d10, d16, d18
    1: (0.6836, 8.4251, 5.3747, 1.9272, 5.082329),
    2: (4.781, 4.3267, 3.2145, 3.5002, 5.670727),
    3: (7.8162, 1.3, 0.936, 3.547, 7.902924),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.2184, -0.00071086, 2.9893e-05, -3.3152e-06, 1.3762e-07),
}  # fmt: skip


def rows(d3, d9, d10, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (18.1384, 1.2, 1.84666),  # 1
        (12.8515, 5.173, 1.60311),
        (229.0224, d3, None),
        (41.3044, 0.7827, 1.6516),
        (5.1749, 3.535, None),  # 5
        (-33.2963, 0.7, 1.56384),
        (20.7633, -0.0132, None),
        (8.2198, 1.7596, 1.80518),
        (13.1948, d9, None),
        (0.0, d10, None),  # 10
        (12.3402, 3.6983, 1.6779),
        (-11.8524, 0.858, None),
        (11.4834, 2.355, 1.60311),
        (-18.6404, 0.1297, None),
        (48.4996, 0.7, 1.84666),  # 15
        (5.5496, d16, None),
        (14.2502, 1.7219, 1.58913),
        (-86.9086, d18, None),  # 18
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
