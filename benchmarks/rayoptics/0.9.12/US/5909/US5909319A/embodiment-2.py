"""Telephoto lens, 17 elements, 180 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d12, d16
    1: (1e10, 6.2309, 3.3368, 40.421),
    2: (431.7529, 14.6676, 11.7735, 23.5476),
    3: (241.791, 35.3034, 3.3368, 11.3485),
}


def rows(d8, d12, d16):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (214.868, 2.25, 1.80454),  # 1
        (76.3, 6.3, 1.49782),
        (-182.0, 0.25, None),
        (65.3, 5.4, 1.49782),
        (293.751, 5.85, None),  # 5
        (71.9, 2.8, 1.79631),
        (36.0, 7.9, 1.603),
        (-4542.586, d8, None),
        (227.315, 1.6, 1.6228),
        (28.26, 2.5, 1.80411),  # 10
        (38.0, 2.3, 1.80454),
        (59.148, d12, None),
        (-113.4, 1.35, 1.80411),
        (140.0, 4.3, 1.79504),
        (-59.4, 1.55, 1.64),  # 15
        (44.484, d16, None),
        (884.167, 1.8, 1.72825),
        (77.0, 5.5, 1.62041),
        (-53.636, 31.1, None),
        (-68.0, 2.3, 1.744),  # 20
        (-311.579, 2.3, None),
        (81.506, 2.5, 1.50137),
        (49.879, 6.2, None),
        (58.0, 6.0, 1.54739),
        (-84.841, 1.8, None),  # 25
        (-100.0, 2.0, 1.54814),
        (2016.0, 54.380923, None),  # 27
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
