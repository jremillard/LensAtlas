"""Zoom lens, 11 elements, 1 to 12.34 mm, f/1.85 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d17, d24
    1: (0.17, 4.44, 2.0, 1.02316),
    2: (2.92, 1.39, 1.22, 2.118806),
    3: (4.75, 0.26, 1.68, 0.952733),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (-1.857e-10, 4.377e-07, -1.216e-08, -1.762e-07, -1.076e-05),
}  # fmt: skip


def rows(d6, d12, d17, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (15.447, 0.261, 1.84666),  # 1
        (6.088, 0.277, None),
        (9.229, 0.827, 1.6968),
        (-65.521, 0.044, None),
        (4.816, 0.958, 1.6968),  # 5
        (51.811, d6, None),
        (14.835, 0.174, 1.7725),
        (1.405, 0.631, None),
        (-4.151, 0.152, 1.72),
        (1.991, 0.174, None),  # 10
        (2.304, 0.479, 1.84666),
        (14.433, d12, None),
        (0.0, 0.326, None),
        (6.782, 0.653, 1.58313),
        (-3.033, 0.112, None),  # 15
        (-2.25, 0.217, 1.60342),
        (-3.454, d17, None),
        (3.161, 0.174, 1.84666),
        (1.761, 0.74, 1.51633),
        (-6.36, 0.043, None),  # 20
        (50.816, 0.413, 1.48749),
        (-6.79, 1.089, None),
        (0.0, 1.089, 1.51633),
        (0.0, d24, None),  # 24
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
