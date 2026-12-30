"""Zoom lens, 7 elements, 6.12 to 29.4 mm, f/2.65 to 6.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (25.05, 2.84, 1.55, 0.9995803),
    2: (6.31, 11.77, 3.35, 1.010688),
    3: (1.2, 26.68, 5.09, 1.001172),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.21, -0.00020591, 2.8062e-07, -7.7952e-08, 4.6987e-10),
    6: (-14.9562, 0.00099172, -2.3288e-05, 1.0086e-06, 1.1548e-08),
    7: (-0.1019, 0.00030519, 4.6409e-06, -4.5398e-08, 4.4918e-08),
    12: (0.0, 7.7905e-05, 1.3463e-05, -1.1244e-06, 4.2406e-08),
    13: (0.0, -0.0014391, 6.689e-05, -6.2325e-07, 9.6776e-09),
    14: (0.0, -0.0017633, 9.7837e-05, -2.0179e-06, 4.4536e-08),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-62.1415, 1.2, 1.768),  # 1
        (7.5461, 2.5, None),
        (14.4687, 2.1342, 1.84666),
        (45.8608, d4, None),
        (0.0, 0.8, None),  # 5
        (13.3314, 1.794, 1.6935),
        (-98.1277, 0.1, None),
        (6.7335, 2.45, 1.48749),
        (27.024, 3.1, 1.84666),
        (5.2131, 3.0, None),  # 10
        (9.5989, 2.9, 1.8061),
        (16.283, d12, None),
        (26.0807, 2.0003, 1.58313),
        (-46.0797, d14, None),
        (0.0, 0.95, 1.54771),  # 15
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),
        (0.0, d18, None),  # 18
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
