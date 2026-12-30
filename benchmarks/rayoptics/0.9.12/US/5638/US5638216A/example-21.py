"""Zoom lens, 9 elements, 1 to 9.5 mm, f/1.6 to 2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d17, d19
    1: (0.15, 3.65, 1.34, 1.42, 0.2546976),
    2: (2.28, 1.52, 0.68, 2.07, 0.2556629),
    3: (3.53, 0.26, 1.34, 1.42, 0.2516669),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (1.9535, -0.023095, -0.00306, -0.0019363, 0.00045636),
    17: (-4.7076, -0.0058418, -0.0020602, -0.0053147, -0.00046424),
}  # fmt: skip


def rows(d5, d11, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (10.0709, 0.1887, 1.80518),  # 1
        (4.6092, 1.1132, 1.60311),
        (-27.1166, 0.0377, None),
        (3.5795, 0.5849, 1.6935),
        (7.691, d5, None),  # 5
        (5.0452, 0.0943, 1.883),
        (1.2947, 0.5821, None),
        (-2.1578, 0.0943, 1.6968),
        (2.0488, 0.2075, None),
        (2.7487, 0.3396, 1.84666),  # 10
        (-27.2922, d11, None),
        (0.0, 0.2075, None),
        (2.8884, 0.5849, 1.58313),
        (-7.7802, d14, None),
        (3.1726, 0.0943, 1.84666),  # 15
        (1.3771, 0.7925, 1.58313),
        (-3.4779, d17, None),
        (0.0, 1.0, 1.51633),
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
