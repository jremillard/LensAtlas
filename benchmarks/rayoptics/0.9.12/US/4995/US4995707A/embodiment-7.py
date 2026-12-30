"""Zoom lens for a video camera, 7 elements, 9 to 54 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.45  # no value depends on it

POSITIONS = {  # d3, d5, d7, d14
    1: (2.454, 2.26, 48.186, 13.5909),
    2: (30.162, 8.033, 14.434, 13.591),
    3: (49.345, 2.311, 1.263, 13.5906),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -3.8647e-05, -1.1873e-07, 5.3843e-10),
    12: (0.0, 0.00075376, -2.2689e-05, -1.3258e-06),
    14: (0.0, -0.00026537, 5.5922e-06, 2.9573e-07),
}  # fmt: skip


def rows(d3, d5, d7, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (47.2936, 1.9999, 1.80518),  # 1
        (29.2889, 11.9987, 1.56965),
        (-237.4779, d3, None),
        (-32.5041, 1.3398, 1.883),
        (22.9554, d5, None),  # 5
        (1181.7011, 2.4984, 1.84666),
        (-48.5476, d7, None),
        (0.0, 1.7728, None),
        (7.6872, 7.091, 1.7495),
        (-59.3248, 0.9925, None),  # 10
        (-8.3538, 0.3666, 1.84666),
        (6.3068, 1.8108, None),
        (10.6274, 3.1079, 1.60311),
        (-8.0215, d14, None),  # 14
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
