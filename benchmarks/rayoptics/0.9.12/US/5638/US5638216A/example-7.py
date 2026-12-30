"""Zoom lens, 12 elements, 1 to 9.51 mm, f/1.4 to 2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d18, d25
    1: (0.15, 3.58, 1.6, 0.8083989),
    2: (1.74, 1.99, 1.14, 1.263925),
    3: (3.33, 0.39, 1.59, 0.8307916),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -0.0146134, -9.43232e-05, 0.000104998),
}  # fmt: skip


def rows(d5, d11, d18, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (6.8723, 0.1966, 1.80518),  # 1
        (3.8593, 1.0322, 1.60311),
        (-29.9795, 0.0328, None),
        (3.2543, 0.5079, 1.51633),
        (7.0248, d5, None),  # 5
        (6.1721, 0.1311, 1.7725),
        (1.1967, 0.5243, None),
        (-2.1406, 0.1311, 1.6968),
        (2.1406, 0.1966, None),
        (2.5843, 0.3277, 1.84666),  # 10
        (44.425, d11, None),
        (0.0, 0.3277, None),
        (2.9868, 0.8356, 1.58313),
        (-3.9633, 0.0246, None),
        (12.2877, 0.3768, 1.6825),  # 15
        (-9.1728, 0.0492, None),
        (-5.7406, 0.1311, 1.834),
        (5.7406, d18, None),
        (3.6597, 0.1311, 1.84666),
        (1.9611, 0.8028, 1.48749),  # 20
        (-4.2504, 0.0246, None),
        (2.7954, 0.4587, 1.48749),
        (71.7608, 0.983, None),
        (0.0, 0.6553, 1.51633),
        (0.0, d25, None),  # 25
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
