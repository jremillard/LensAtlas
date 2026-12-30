"""Zoom lens, 5 elements, 4.1 to 11.8 mm, f/2.7 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.2  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (10.71, 1.677, 1.214773),
    2: (2.974, 5.691, 1.188346),
    3: (0.5, 9.343, 1.173687),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000623, -5.02e-06, 6.61e-08, 7.46e-10),
    2: (0.0, -0.000392, 5.86e-05, -4.11e-06, 9.23e-08),
    7: (0.0, 0.00711, 0.000201, -0.000294, 3.24e-05),
    8: (0.0, 0.028, -0.00315, 2.27e-05, 1.84e-05),
    9: (0.0, 0.0256, -0.000798, 0.000376, 3.43e-05),
    10: (0.0, 0.00198, -7.44e-05, 4.54e-05, -1.19e-06),
    11: (0.0, 0.00413, -0.000355, 6.8e-05, 1.09e-06),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-26.428, 0.8, 1.53048),  # 1
        (4.604, 1.341, None),
        (6.72, 1.818, 1.5834),
        (14.31, d4, None),
        (0.0, 0.0, None),  # 5
        (2.765, 1.499, 1.53048),
        (-5.275, 0.5, None),
        (-2.838, 0.998, 1.5834),
        (36.048, d9, None),
        (9.723, 1.616, 1.53048),  # 10
        (-27.313, 1.895, None),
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
