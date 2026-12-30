"""Zoom lens, 8 elements, 36.5 to 102.002 mm, f/2.88 to 5.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15
    1: (28.725, 7.08855),
    2: (11.259, 16.8662),
    3: (0.8, 33.22464),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-1.126719, -5.80456e-06, -6.27907e-08, 4.12196e-10, -2.31451e-12),
    14: (-0.751233, -1.43314e-05, -3.24098e-08, 5.04653e-11, -7.38436e-14),
}  # fmt: skip


def rows(d4, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-83.405, 0.8, 1.883),  # 1
        (32.25, 1.214, None),
        (34.368, 3.894, 1.80518),
        (364.341, d4, None),
        (15.709, 6.746, 1.48749),  # 5
        (-87.196, 0.8, 1.84666),
        (-567.432, 0.8, None),
        (0.0, 0.8, None),
        (25.807, 13.495, 1.48749),
        (-11.141, 0.8, 1.883),  # 10
        (1005.622, 11.431, None),
        (96.113, 3.513, 1.74077),
        (-47.797, 9.183, None),
        (-12.686, 0.8, 1.497),
        (-214.117, d15, None),  # 15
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
