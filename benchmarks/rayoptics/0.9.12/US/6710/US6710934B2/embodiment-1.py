"""Zoom lens, 7 elements, 5.91 to 17.1 mm, f/2.84 to 5.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (14.504, 5.275, 2.589, 1.708441),
    2: (5.277, 11.341, 3.081, 1.704107),
    3: (2.45, 18.365, 2.611, 1.694106),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.623771, -3.31139e-05, 4.79755e-06, -2.1907e-07, 1.09278e-09),
    6: (-3.87469, -0.000281393, -3.64877e-05, -1.17607e-06, 3.06879e-08),
    7: (0.030886, 1.57658e-06, -1.1092e-05, -1.79964e-06, 1.20179e-07),
    12: (-23.847538, -0.000638389, 2.49517e-05, -3.34747e-07, -1.01431e-08),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (97.862, 1.5, 1.806),  # 1
        (4.805, 1.46, None),
        (8.013, 2.15, 1.847),
        (21.56, d4, None),
        (0.0, 0.65, None),  # 5
        (8.409, 2.72, 1.515),
        (-10.781, 0.18, None),
        (13.183, 1.88, 1.804),
        (-5.427, 0.6, 1.648),
        (4.705, d10, None),  # 10
        (83.143, 1.66, 1.515),
        (-14.852, d12, None),
        (0.0, 2.35, 1.517),
        (0.0, d14, None),  # 14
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
