"""Zoom lens, 5 elements, 5.23 to 14.6 mm, f/3.25 to 4.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 5
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d10
    1: (26.01, 0.0),
    2: (3.36, 9.14),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.33, 4.224e-05, -5.674e-07, 2.4e-09),
    2: (-1.31, 0.0008976, 1.153e-06, 0.0),
    6: (0.19, -0.0001135, -7.875e-07, -2.9e-08),
    7: (-3.9, 0.0005824, 3.645e-06, 2.8e-08),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (564.0, 1.4, 1.5108),  # 1
        (4.61, 4.14, None),
        (9.199, 2.38, 1.7343),
        (13.48, d4, None),
        (0.0, 0.88, None),  # 5
        (6.77, 2.74, 1.5108),
        (-55.2, 1.57, None),
        (0.0, 1.0, 1.83932),
        (5.8, 3.07, 1.48914),
        (-8.946, d10, None),  # 10
        (0.0, 1.75, 1.51872),
        (0.0, 11.95, None),  # 12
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
print(json.dumps(out))
