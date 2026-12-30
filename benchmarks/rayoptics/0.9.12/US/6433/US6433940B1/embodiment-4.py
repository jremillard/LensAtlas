"""Zoom lens, 11 elements, 39.319 to 193.303 mm, f/4.96 to 14.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d20
    1: (3.67904, 12.35828, 8.28699),
    2: (12.48341, 5.7833, 30.87775),
    3: (20.98, 0.5, 86.83828),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.0859, 7.1654e-05, 2.9034e-07, -2.2409e-09, -1.9366e-10),
    14: (-5.2953, 3.2462e-05, 1.2152e-07, -1.8474e-09, 1.7629e-11),
}  # fmt: skip


def rows(d4, d13, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-36.3477, 1.2, 1.84666),  # 1
        (-54.715, 0.2, None),
        (25.5347, 2.4505, 1.497),
        (-127.2069, d4, None),
        (0.0, 2.0, None),  # 5
        (-16.7002, 1.0, 1.7725),
        (8.7781, 3.3498, 1.69895),
        (-72.9099, 0.2, None),
        (29.3486, 3.1237, 1.58913),
        (-19.2291, 0.7122, None),  # 10
        (-27.2785, 1.0, 1.80518),
        (26.3908, 3.63, 1.6968),
        (-14.785, d13, None),
        (-39.6276, 0.25, 1.53416),
        (-49.3489, 1.3, 1.7725),  # 15
        (44.1627, 0.1, None),
        (33.3027, 3.559, 1.80518),
        (-189.4038, 4.5556, None),
        (-14.572, 1.5, 1.6968),
        (-317.8457, d20, None),  # 20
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
