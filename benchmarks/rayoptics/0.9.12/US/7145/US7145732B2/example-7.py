"""Zoom lens, 5 elements, 3.6 to 10.2 mm, f/3 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.18  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (13.523, 0.189, 0.810723),
    2: (3.345, 3.104, 0.8121379),
    3: (0.1, 5.781, 0.8106324),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00238, -7.71e-05, 1.18e-06, -7.31e-09),
    2: (0.0, 0.00573, 2.1e-05, -9.98e-06, 1.76e-07),
    3: (0.0, 0.00221, -9e-05, 1.9e-06, -6.81e-08),
    7: (0.0, 0.00864, 2.59e-05, -0.00121, 0.000407),
    8: (0.0, 0.0411, -0.00462, -0.000537, 0.000475),
    9: (0.0, 0.0278, -0.000852, 0.000157, 6.11e-05),
    10: (0.0, 0.00186, 0.000151, -2.55e-06, 1.49e-08),
    11: (0.0, 0.00902, -0.00263, 0.000635, -3.99e-05),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-26.958, 2.028, 1.53048),  # 1
        (6.919, 1.113, None),
        (5.459, 2.651, 1.5834),
        (7.046, d4, None),
        (0.0, 0.0, None),  # 5
        (2.773, 1.439, 1.53048),
        (-5.059, 0.5, None),
        (-2.31, 1.306, 1.5834),
        (-15.521, d9, None),
        (6.186, 3.495, 1.53048),  # 10
        (32.775, 0.882, None),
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
