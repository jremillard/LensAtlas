"""Zoom lens, 10 elements, 4.05 to 121.47 mm, f/1.85 to 4.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.2  # no value depends on it

POSITIONS = {  # d5, d11, d16, d19
    1: (1.18, 32.91, 11.39, 7.88022),
    2: (25.8, 8.29, 4.95, 14.32),
    3: (31.96, 2.14, 15.64, 3.63),
}

ASPHERES = {  # surface: K, A5, A6, A7, A8, A9
    13: (0.46472, -1.02406e-08, 0.0, 1.11769e-08, 0.0, -3.81049e-10),
    14: (-57.9269, 6.5282e-06, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d16, d19):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (93.29921, 1.57895, 1.84666),  # 1
        (32.03515, 7.75476, 1.6968),
        (-432.069, 0.33553, None),
        (31.55042, 4.1306, 1.83481),
        (79.2039, d5, None),  # 5
        (42.30873, 0.98684, 1.883),
        (7.9474, 2.63145, None),
        (-32.9449, 0.98684, 1.804),
        (9.42246, 1.79096, None),
        (12.65834, 2.35823, 1.92286),  # 10
        (35.86117, d11, None),
        (0.0, 2.05931, None),
        (15.86489, 4.33576, 1.58313),
        (-44.5237, 0.70142, None),
        (18.04706, 1.08553, 1.84666),  # 15
        (12.22853, d16, None),
        (26.23259, 5.35382, 1.65844),
        (-8.31712, 0.98684, 1.84666),
        (-16.9369, d19, None),
        (0.0, 5.985, None),  # 20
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
                coefs=[0.0, 0.0, 0.0, 0.0, *terms],  # starts with r^1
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
