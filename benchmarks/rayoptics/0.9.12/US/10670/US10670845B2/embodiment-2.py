"""Zoom lens, 23 elements, 11 to 440 mm, f/2.1 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 0.55  # no value depends on it

POSITIONS = {  # d10, d16, d18, d21
    1: (1.12, 2.94, 141.84, 1.8),
    2: (110.91, 4.19, 6.85, 25.74),
    3: (121.12, 4.46, 8.45, 13.66),
    4: (124.11, 4.67, 17.12, 1.79),
}

ASPHERES = {  # surface: K, A4, A6, A8
    18: (38.8016, -4.96524e-06, -5.025e-09, 2.51247e-13),
}  # fmt: skip


def rows(d10, d16, d18, d21):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (793.443, 3.0, 1.8061),  # 1
        (154.155, 1.0, None),
        (154.31, 14.61, 1.43387),
        (-459.024, 10.89, None),
        (177.864, 8.58, 1.43387),  # 5
        (845.646, 0.2, None),
        (156.955, 8.87, 1.43387),
        (601.578, 0.2, None),
        (133.153, 9.97, 1.43387),
        (622.166, d10, None),  # 10
        (1276.681, 1.0, 1.8515),
        (21.326, 6.59, None),
        (-61.603, 0.9, 1.816),
        (2441.976, 0.7, None),
        (59.038, 6.26, 1.8081),  # 15
        (-37.64, d16, None),
        (-32.623, 1.1, 1.83481),
        (264.759, d18, None),
        (-57.004, 1.3, 1.6968),
        (119.202, 3.58, 1.84666),  # 20
        (-2847.323, d21, None),
        (0.0, 1.0, None),
        (335.848, 5.89, 1.60738),
        (-65.292, 0.15, None),
        (97.925, 6.23, 1.51823),  # 25
        (-134.259, 0.35, None),
        (59.252, 8.29, 1.48749),
        (-81.639, 1.5, 1.834),
        (197.726, 0.15, None),
        (31.205, 8.33, 1.48749),  # 30
        (-1181.61, 1.5, 1.883),
        (35.138, 50.0, None),
        (73.266, 6.38, 1.57501),
        (-56.068, 0.2, None),
        (82.153, 1.2, 1.816),  # 35
        (31.275, 6.06, 1.51742),
        (-164.68, 0.2, None),
        (80.201, 5.97, 1.497),
        (-30.677, 1.2, 1.883),
        (70.986, 2.0, None),  # 40
        (26.025, 3.51, 1.51823),
        (48.262, 3.8, None),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.5168),
        (0.0, 8.9, None),  # 45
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
