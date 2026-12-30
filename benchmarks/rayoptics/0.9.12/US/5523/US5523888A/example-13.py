"""Zoom lens, 11 elements, 29.09 to 101.23 mm, f/4.6 to 9.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d9, d16, d22
    1: (11.14, 1.02, 8.84, 7.988402),
    2: (8.17, 4.32, 3.07, 27.47326),
    3: (0.66, 7.18, 0.59, 55.49359),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (4.913, -0.0001096, -8.682e-07, -5.993e-09),
    15: (1.189, 2.496e-05, 1.855e-07, 1.056e-09),
    16: (-4.044e-05, 1.201e-06, 3.462e-10, 7.001e-11),
}  # fmt: skip


def rows(d6, d9, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-710.58, 2.2, 1.5927),  # 1
        (-49.11, 0.7, None),
        (-33.11, 1.2, 1.8348),
        (29.53, 0.28, None),
        (30.8, 2.5, 1.84665),  # 5
        (606.2, d6, None),
        (19.06, 0.9, 1.84665),
        (13.2, 3.8, 1.48749),
        (-30.69, d9, None),
        (0.0, 3.33, None),  # 10
        (-24.42, 1.31, 1.80518),
        (-79.74, 0.45, None),
        (-42.23, 6.91, 1.69679),
        (-12.5, 0.5, None),
        (-19.63, 2.0, 1.49171),  # 15
        (-16.68, d16, None),
        (-34.37, 2.7, 1.80518),
        (-19.08, 1.06, None),
        (-29.41, 1.3, 1.77249),
        (-99.21, 4.0, None),  # 20
        (-15.95, 1.5, 1.77249),
        (158.2, d22, None),  # 22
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
