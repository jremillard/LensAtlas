"""Zoom lens, 13 elements, 29 to 100.96 mm, f/3.34 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d12, d18, d24
    1: (9.49, 1.8, 2.54, 12.49, 6.772749),
    2: (6.05, 5.87, 1.91, 5.8, 24.85078),
    3: (3.05, 10.42, 0.36, 0.9, 56.29574),
}

ASPHERES = {  # surface: K, A4, A6
    15: (-20.62, -4.947e-06, 9.557e-08),
}  # fmt: skip


def rows(d4, d9, d12, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (-87.2, 1.3, 1.77249),  # 1
        (22.28, 2.4, None),
        (29.29, 2.5, 1.80518),
        (85.63, d4, None),
        (42.51, 1.0, 1.80518),  # 5
        (17.86, 3.1, 1.48749),
        (-199.28, 0.2, None),
        (21.73, 3.0, 1.58312),
        (-55.14, d9, None),
        (-21.86, 1.0, 1.71999),  # 10
        (23.02, 2.5, 1.68893),
        (-62.92, d12, None),
        (0.0, 1.1, None),
        (231.67, 1.8, 1.80518),
        (-49.5, 0.12, None),  # 15
        (88.82, 1.1, 1.84665),
        (19.67, 3.9, 1.48749),
        (-19.84, d18, None),
        (-64.71, 2.2, 1.84665),
        (-31.72, 1.74, None),  # 20
        (-34.44, 1.5, 1.77249),
        (-12902.89, 4.2, None),
        (-16.92, 1.5, 1.77249),
        (-115.97, d24, None),  # 24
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
