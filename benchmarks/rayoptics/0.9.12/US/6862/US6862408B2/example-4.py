"""Zoom lens, 7 elements, 4.414 to 13.501 mm, f/2.82 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d10, d13
    1: (24.68, 0.18, 3.35),
    2: (8.98, 5.91, 3.45),
    3: (2.0, 15.38, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.664, -1.46542e-11, 8.11091e-10, -4.88691e-12, -4.13146e-11),
    6: (-0.006, -0.000290892, 1.51972e-06, -1.20416e-06, 3.30172e-09),
    10: (-4.43, 7.07242e-13, -3.27642e-11, -1.02075e-10, 9.05277e-15),
}  # fmt: skip


def rows(d4, d10, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (63.617, 2.12, 1.6935),  # 1
        (6.538, 3.55, None),
        (11.87, 2.17, 1.84666),
        (19.01, d4, None),
        (0.0, 0.8, None),  # 5
        (5.378, 2.86, 1.7725),
        (11.272, 0.69, 1.84666),
        (4.648, 2.91, None),
        (13.776, 2.24, 1.58913),
        (-20.661, d10, None),  # 10
        (14.943, 0.8, 1.84666),
        (7.838, 3.29, 1.7725),
        (-8009.973, d13, None),
        (0.0, 1.44, 1.54771),
        (0.0, 0.8, None),  # 15
        (0.0, 0.8, 1.51633),
        (0.0, 1.2, None),  # 17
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
