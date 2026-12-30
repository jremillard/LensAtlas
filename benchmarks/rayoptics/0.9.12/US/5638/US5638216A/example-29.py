"""Zoom lens, 9 elements, 1 to 7.6 mm, f/1.85 to 2.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d19
    1: (0.16, 2.38, 0.88, 0.971707),
    2: (1.52, 1.02, 0.29, 1.566208),
    3: (2.32, 0.22, 1.05, 0.796449),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.002521, -0.03515, -0.0008875, 0.0008008),
    17: (0.1254, 0.01253, 0.01413, -0.0156),
}  # fmt: skip


def rows(d5, d11, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (7.171, 0.1592, 1.80518),  # 1
        (3.192, 0.6688, 1.60311),
        (-18.159, 0.0318, None),
        (2.408, 0.414, 1.6935),
        (5.032, d5, None),  # 5
        (3.487, 0.0796, 1.883),
        (0.966, 0.4051, None),
        (-1.463, 0.0796, 1.60311),
        (1.463, 0.1752, None),
        (2.017, 0.2229, 1.84666),  # 10
        (28.48, d11, None),
        (0.0, 0.1911, None),
        (2.539, 0.4936, 1.58313),
        (-3.802, d14, None),
        (5.525, 0.0796, 1.84666),  # 15
        (1.567, 0.5573, 1.58313),
        (-2.347, 0.7484, None),
        (0.0, 0.8439, 1.51633),
        (0.0, d19, None),  # 19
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
