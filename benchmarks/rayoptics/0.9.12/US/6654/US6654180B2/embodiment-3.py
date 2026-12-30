"""Zoom lens, 5 elements, 6.06 to 11.21 mm, f/3.3 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (9.524, 7.827, 0.0006869112),
    2: (5.254, 9.499, 0.0004702765),
    3: (2.112, 11.775, 0.0001809489),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-4.68083, 0.000362433, 4.36244e-07, 3.61685e-07, -6.56129e-09),
    6: (-0.9105054, 0.000411495, -1.87979e-05, -3.49109e-06, -2.32073e-08),
    7: (0.40135, 0.000893866, -0.000147881, 8.70091e-06, 3.59366e-08),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (20.65, 0.85, 1.80348),  # 1
        (4.1836, 1.71705, None),
        (5.5146, 1.6, 1.84667),
        (7.8945, d4, None),
        (0.0, 0.8, None),  # 5
        (4.2463, 1.5, 1.69078),
        (-32.8833, 0.14437, None),
        (8.8085, 0.66366, 1.84667),
        (3.5, 2.176, None),
        (20.3472, 1.4, 1.48749),  # 10
        (-11.4698, d11, None),
        (0.0, 1.3, 1.5168),
        (0.0, d13, None),  # 13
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
