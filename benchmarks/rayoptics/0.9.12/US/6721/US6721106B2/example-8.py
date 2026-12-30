"""Zoom lens, 7 elements, 1.6 to 4.6 mm, f/2.44 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.08  # no value depends on it

POSITIONS = {  # d2, d6, d11, d15
    1: (2.923, 7.717, 0.897, 1.207061),
    2: (4.841, 2.047, 4.648, 1.20984),
    3: (3.019, 1.0, 7.518, 1.21126),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0019149, 0.0014015, -0.00037347, 3.101e-05),
    4: (0.0, -0.0067645, -6.0143e-05, -0.00046412, 0.0),
    11: (0.0, 0.0037565, 0.00066871, -8.0434e-05, 0.0),
    13: (0.0, 0.0052954, -0.0007558, 0.00015734, 0.0),
}  # fmt: skip


def rows(d2, d6, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (7.967, 0.8, 1.7545),  # 1
        (3.205, d2, None),
        (14.015, 1.0, 1.5251),
        (2.338, 2.084, None),
        (5.334, 3.47, 1.84666),  # 5
        (8.028, d6, None),
        (0.0, 0.6, None),
        (4.296, 3.644, 1.7605),
        (-4.2, 0.01, 1.514),
        (-4.2, 0.75, 1.84666),  # 10
        (-159.225, d11, None),
        (-8.166, 2.207, 1.5251),
        (-3.963, 0.5, None),
        (0.0, 3.4, 1.5168),
        (0.0, d15, None),  # 15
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
