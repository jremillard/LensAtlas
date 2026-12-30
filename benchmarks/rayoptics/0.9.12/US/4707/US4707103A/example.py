"""Zoom lens, 8 elements, 36 to 68 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16, d19
    1: (17.019, 4.0, 21.00044),
    2: (7.198, 10.603, 21.01563),
    3: (0.514, 19.092, 21.04214),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -1.5354e-06, 3.2245e-09, 4.4173e-12),
    2: (0.0, -2.3212e-06, -1.9659e-09, 8.2312e-12),
}  # fmt: skip


def rows(d4, d16, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-180.93, 1.37, 1.7725),  # 1
        (20.08, 3.11, None),
        (24.24, 3.5, 1.80518),
        (44.2, d4, None),
        (26.95, 5.0, 1.6968),  # 5
        (-114.77, 0.2, None),
        (15.24, 5.27, 1.6516),
        (37.13, 1.12, None),
        (-630.57, 2.3, 1.84666),
        (12.71, 1.02, None),  # 10
        (26.49, 4.0, 1.6727),
        (-45.53, 0.5, None),
        (0.0, 1.0, None),
        (0.0, 7.0, 1.51633),
        (0.0, 1.0, None),  # 15
        (0.0, d16, None),
        (-19.5, 1.2, 1.7725),
        (54.26, 6.0, 1.59551),
        (-19.93, d19, None),  # 19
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
