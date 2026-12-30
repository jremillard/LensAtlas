"""Zoom lens, 18 elements, 200 to 599.998 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d16, d21, d24, d31
    1: (5.08, 75.088, 3.209, 116.226019),
    2: (39.968, 37.238, 6.172, 116.225154),
    3: (51.314, 0.698, 31.365, 116.230369),
}


def rows(d16, d21, d24, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (282.706, 12.0, 1.49782),  # 1
        (-892.613, 0.5, None),
        (130.0, 5.6, 1.75692),
        (89.0, 20.0, 1.49782),
        (407.679, 67.792, None),  # 5
        (-1248.466, 3.5, 1.713),
        (141.163, 5.5, None),
        (-626.031, 3.5, 1.74443),
        (153.034, 1.5, None),
        (148.647, 6.7, 1.68893),  # 10
        (-986.249, 25.445, None),
        (234.078, 5.5, 1.62041),
        (-708.172, 0.2, None),
        (181.038, 3.1, 1.75692),
        (108.0, 7.7, 1.5186),  # 15
        (-457.625, d16, None),
        (7497.915, 2.1, 1.6516),
        (66.642, 5.0, None),
        (-73.353, 2.3, 1.713),
        (69.0, 4.0, 1.86074),  # 20
        (520.648, d21, None),
        (195.649, 7.2, 1.61272),
        (-49.5, 2.4, 1.75692),
        (-124.538, d24, None),
        (69.3, 4.6, 1.49782),  # 25
        (131.261, 52.4, None),
        (118.0, 4.7, 1.54739),
        (-135.5, 14.8, None),
        (-63.0, 2.3, 1.79668),
        (95.0, 5.2, 1.50137),  # 30
        (-78.644, d31, None),  # 31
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
