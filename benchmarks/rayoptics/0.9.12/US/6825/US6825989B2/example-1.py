"""Zoom lens, 17 elements, 7.26 to 74.749 mm, f/2.8 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d14, d17, d22, d25, d30
    1: (1.68869, 44.76569, 19.00232, 1.5, 8.26323, 4.69246),
    2: (10.56701, 23.28314, 11.35026, 7.83915, 8.96815, 5.30046),
    3: (29.85764, 12.25974, 8.661, 11.97947, 6.46694, 6.3506),
    4: (47.13961, 6.30842, 6.27017, 16.0405, 5.08222, 6.06512),
    5: (57.82811, 2.57394, 0.99971, 22.86634, 5.08574, 4.50622),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, 2.1263e-05, 1.5727e-08, 3.961e-11),
    18: (0.0, -1.9875e-05, -1.3029e-08, 5.1888e-11),
    26: (0.0, -1.7061e-05, -8.7539e-09, 1.1345e-10),
}  # fmt: skip


def rows(d6, d14, d17, d22, d25, d30):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (144.6796, 2.6, 1.84666),  # 1
        (82.7855, 0.2, None),
        (86.4734, 6.625, 1.497),
        (-587.8788, 0.2, None),
        (67.2317, 4.9655, 1.6968),  # 5
        (245.5595, d6, None),
        (-20800.0, 1.7, 1.7725),
        (17.9014, 8.5657, None),
        (-66.4539, 0.2, 1.53508),
        (-145.6382, 1.3, 1.7725),  # 10
        (275.5575, 4.1902, None),
        (-23.6269, 1.179, 1.48749),
        (-120.2094, 4.4826, 1.84666),
        (-36.0216, d14, None),
        (-13.3441, 1.3, 1.7725),  # 15
        (-14.7782, 1.0476, None),
        (0.0, d17, None),
        (22.2411, 5.1519, 1.497),
        (-44.3261, 0.1026, None),
        (66.0894, 1.101, 1.8061),  # 20
        (17.846, 5.1279, 1.497),
        (-87.9421, d22, None),
        (-55.9458, 0.9, 1.51633),
        (13.4125, 3.2354, 1.84666),
        (19.3681, d25, None),  # 25
        (26.8826, 4.2125, 1.497),
        (-27.8744, 0.15, None),
        (279.7814, 4.1538, 1.618),
        (-15.8089, 1.0, 1.84666),
        (-57.4983, d30, None),  # 30
        (0.0, 16.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 2.6, 1.54771),
        (0.0, 1.0, None),
        (0.0, 0.75, 1.51633),  # 35
        (0.0, 1.24, None),  # 36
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
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
