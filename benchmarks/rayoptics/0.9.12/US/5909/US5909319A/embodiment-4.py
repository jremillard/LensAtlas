"""Telephoto lens, 15 elements, 200 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d12, d16
    1: (1e10, 6.6619, 3.8799, 44.9805),
    2: (479.3032, 16.026, 13.244, 26.2523),
    3: (268.4425, 39.0502, 3.8799, 12.5922),
}


def rows(d8, d12, d16):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (238.742, 2.5, 1.80454),  # 1
        (85.61, 7.0, 1.49782),
        (-198.0, 0.3, None),
        (72.2, 6.0, 1.49782),
        (326.39, 6.5, None),  # 5
        (79.0, 3.1, 1.79631),
        (39.7, 8.8, 1.603),
        (5606.865, d8, None),
        (251.151, 1.8, 1.6172),
        (31.457, 2.8, 1.80411),  # 10
        (37.0, 2.5, 1.80454),
        (65.099, d12, None),
        (-125.0, 1.5, 1.80411),
        (166.0, 4.4, 1.79504),
        (-66.0, 1.7, 1.64),  # 15
        (49.557, d16, None),
        (1040.563, 2.0, 1.68893),
        (66.1, 6.0, 1.62041),
        (-60.023, 46.5, None),
        (-67.7, 2.5, 1.76684),  # 20
        (6038.104, 0.4, None),
        (114.602, 5.0, 1.54814),
        (-146.457, 56.4492, None),  # 23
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
