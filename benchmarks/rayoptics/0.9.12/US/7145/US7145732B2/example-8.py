"""Zoom lens, 5 elements, 3.9 to 11.3 mm, f/2.7 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.2  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (10.73, 1.055, 1.463424),
    2: (3.236, 5.419, 1.410193),
    3: (0.8, 9.321, 1.419576),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00067, -4.19e-06, -1.93e-07, 6.86e-09),
    2: (0.0, -0.000745, 6.56e-05, -4.85e-06, 7.14e-08),
    7: (0.0, 0.0101, -0.000358, -0.000488, 6.3e-05),
    8: (0.0, 0.0294, -0.00466, -0.000164, 8.16e-05),
    9: (0.0, 0.0251, -0.00103, 0.000176, 0.000125),
    10: (0.0, 0.00189, -0.000193, 4.16e-05, -6.31e-07),
    11: (0.0, 0.00371, -0.000379, 4.33e-05, 7.54e-07),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-18.108, 0.8, 1.493),  # 1
        (4.631, 1.401, None),
        (7.014, 1.835, 1.5834),
        (14.74, d4, None),
        (0.0, 0.0, None),  # 5
        (2.572, 1.65, 1.493),
        (-5.153, 0.5, None),
        (-2.738, 1.053, 1.5834),
        (61.133, d9, None),
        (25.149, 1.451, 1.53048),  # 10
        (-8.15, 2.137, None),
        (0.0, 1.0, 1.5168),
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
