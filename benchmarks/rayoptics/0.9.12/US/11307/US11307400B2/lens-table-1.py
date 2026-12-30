"""Zoom lens, 25 elements, 8.97 to 139.09 mm, f/1.9 to 2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 32
EPD = 0.45  # no value depends on it

POSITIONS = {  # d17, d24, d27, d31, d48
    1: (1.17, 44.48, 8.62, 6.38, 7.198706),
    2: (45.05, 5.48, 9.82, 0.29, 7.198983),
    3: (49.93, 4.4, 2.22, 4.1, 7.183151),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    18: (172.144, 9.19589e-06, -1.71369e-08, 5.48441e-11, -3.19872e-13, 7.81761e-16),
}  # fmt: skip


def rows(d17, d24, d27, d31, d48):
    """Surfaces 1 to 48: radius (0 is flat), thickness, index."""
    return [
        (-2739.46495, 2.5, 1.805181),  # 1
        (205.98989, 7.29908, None),
        (2126.26976, 2.5, 1.800999),
        (431.78657, 6.46485, 1.43387),
        (-294.19261, 0.2, None),  # 5
        (737.50581, 4.0048, 1.43387),
        (-389.59651, 8.96865, None),
        (-1996.14813, 8.39539, 1.43387),
        (-105.23558, 2.78371, None),
        (-80.40014, 2.4, 1.749505),  # 10
        (-137.98129, 0.15, None),
        (205.74302, 5.37081, 1.59522),
        (-688.44975, 0.2, None),
        (766.60665, 5.8859, 1.59522),
        (-166.15828, 0.47, None),  # 15
        (49.47447, 5.24681, 1.76385),
        (80.44158, d17, None),
        (250.56517, 1.07, 2.0033),
        (15.75387, 5.08366, None),
        (-335.94788, 7.12036, 1.808095),  # 20
        (-13.90882, 0.81, 1.882997),
        (47.46254, 0.23, None),
        (31.1405, 2.97701, 1.761821),
        (525.00963, d24, None),
        (-20.49118, 0.75, 1.756998),  # 25
        (72.1189, 4.92901, 1.84649),
        (-76.69435, d27, None),
        (-137.79219, 4.30182, 1.639999),
        (-43.89438, 0.15, None),
        (87.53367, 2.63496, 1.51633),  # 30
        (-152.49568, d31, None),
        (0.0, 0.74, None),
        (47.33141, 3.5, 1.58913),
        (107.31103, 2.0, 1.95375),
        (77.30381, 35.0, None),  # 35
        (32.16272, 4.30491, 1.48749),
        (-9350.34066, 0.2, None),
        (262.8149, 1.0, 1.882997),
        (19.68393, 6.72832, 1.496999),
        (-213.64163, 0.17049, None),  # 40
        (43.24329, 7.71355, 1.548141),
        (-22.79528, 1.0, 1.882997),
        (280.97429, 2.7486, None),
        (54.43612, 7.49618, 1.48749),
        (-30.60306, 4.5, None),  # 45
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, d48, None),  # 48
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
