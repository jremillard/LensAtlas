"""Zoom lens, 16 elements, 7.286 to 74.698 mm, f/2.8 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d15, d16, d21, d24, d29
    1: (1.0, 56.60227, 20.20946, 2.22975, 8.05739, 6.1942),
    2: (12.01687, 27.25102, 14.09927, 4.07145, 8.70338, 9.2233),
    3: (29.52891, 13.50469, 10.84298, 6.73846, 6.5436, 12.5533),
    4: (47.09799, 7.09969, 7.36903, 9.29928, 6.01591, 8.60639),
    5: (58.40761, 2.5, 1.55935, 14.66227, 6.08811, 14.3862),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 5.6253e-06, 8.1204e-09, -1.5465e-10),
    17: (0.0, -1.0911e-05, -8.6347e-10, -3.2657e-11),
    25: (0.0, -1.8333e-05, -3.1998e-09, 1.0415e-10),
}  # fmt: skip


def rows(d6, d15, d16, d21, d24, d29):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (132.6548, 2.6, 1.84666),  # 1
        (79.4364, 0.4361, None),
        (85.8501, 6.6634, 1.60311),
        (40600.0, 0.2, None),
        (59.6705, 6.1756, 1.497),  # 5
        (294.2591, d6, None),
        (98.7402, 1.5, 1.7725),
        (14.893, 9.4296, None),
        (-32.3971, 1.3643, 1.7725),
        (70.862, 2.0091, None),  # 10
        (-72.321, 0.2, 1.53508),
        (-200.0, 1.2, 1.6935),
        (67.0853, 0.2, None),
        (44.8428, 6.9613, 1.68893),
        (-35.6841, d15, None),  # 15
        (0.0, d16, None),
        (21.0081, 2.9255, 1.497),
        (-984000.0, 0.1774, None),
        (34.1654, 1.1208, 1.7725),
        (14.0687, 4.9352, 1.497),  # 20
        (-74.9646, d21, None),
        (-61.8007, 0.9, 1.51633),
        (16.0108, 1.8375, 1.84666),
        (22.557, d24, None),
        (32.5943, 4.3313, 1.497),  # 25
        (-33.8655, 0.15, None),
        (53.1963, 1.1524, 1.84666),
        (18.3125, 3.6734, 1.497),
        (-121.7913, d29, None),
        (0.0, 16.0, 1.51633),  # 30
        (0.0, 1.0, None),
        (0.0, 2.6, 1.54771),
        (0.0, 1.0, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.24, None),  # 35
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
