"""Zoom lens, 11 elements, 4.61 to 44.51 mm, f/1.85 to 2.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d11, d18, d21
    1: (0.56, 14.61, 4.41, 7.17096),
    2: (11.07, 4.11, 1.86, 9.723491),
    3: (14.57, 0.61, 5.94, 5.637008),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.99537, -1.7401e-05, -2.2296e-06, 1.6753e-07, -3.7334e-09),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (38.786, 1.2, 1.84666),  # 1
        (19.031, 4.6, 1.6968),
        (1433.938, 0.17, None),
        (17.19, 2.86, 1.6968),
        (46.412, d5, None),  # 5
        (37.651, 0.7, 1.83481),
        (5.925, 1.81, None),
        (-16.833, 0.7, 1.7725),
        (9.13, 1.59, None),
        (12.637, 1.2, 1.92286),  # 10
        (53.33, d11, None),
        (8.204, 2.42, 1.58313),
        (-67.411, 1.04, None),
        (0.0, 1.71, None),
        (16.48, 0.7, 1.84666),  # 15
        (7.376, 0.47, None),
        (16.155, 1.3, 1.60311),
        (-56.332, d18, None),
        (11.744, 2.5, 1.6968),
        (-9.481, 0.7, 1.80518),  # 20
        (-39.336, d21, None),  # 21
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
