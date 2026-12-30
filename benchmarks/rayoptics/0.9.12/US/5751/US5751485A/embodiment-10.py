"""Telephoto lens, 10 elements, 105 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d11
    1: (1e10, 29.60251, 3.81331),
    2: (246.63, 27.91741, 37.51551),
    3: (143.21, 26.26181, 70.62801),
}


def rows(d6, d11):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (89.1351, 4.3, 1.6968),  # 1
        (-825.4576, 0.2, None),
        (34.325, 6.0, 1.6968),
        (84.7777, 2.0, None),
        (177.7491, 2.0, 1.62588),  # 5
        (26.8115, d6, None),
        (-30.2229, 2.0, 1.64831),
        (-2217.9336, 7.5, 1.6935),
        (-38.62, 0.2, None),
        (637.4222, 4.3, 1.72),  # 10
        (-68.9166, d11, None),
        (-78.6995, 3.5, 1.80458),
        (-53.1971, 13.2122, None),
        (-41.0458, 2.0, 1.79631),
        (219.6269, 1.5618, None),  # 15
        (179.0941, 4.5, 1.74443),
        (-80.8457, 1.0, None),
        (-107.7394, 1.5, 1.84042),
        (-148.5156, 39.682511, None),  # 19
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
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
