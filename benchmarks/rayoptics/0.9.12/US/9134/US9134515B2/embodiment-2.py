"""Telephoto lens, 15 elements, 180 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d16, d17, d22
    1: (1e10, 4.63, 29.35, 24.67, 41.48),
    2: (438.47, 18.38, 15.6, 11.59, 54.57),
    3: (265.83, 30.84, 3.13, 1.5, 64.66),
}


def rows(d11, d16, d17, d22):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (92.537, 10.45, 1.48749),  # 1
        (-109.141, 9.1, None),
        (-76.295, 2.0, 1.79504),
        (260.003, 1.18, None),
        (104.768, 7.37, 1.48749),  # 5
        (-101.201, 2.42, None),
        (81.14, 3.4, 1.92286),
        (201.391, 0.67, None),
        (59.871, 1.92, 1.90366),
        (31.873, 8.57, 1.48749),  # 10
        (263.089, d11, None),
        (-566.181, 2.06, 1.7725),
        (50.757, 5.28, None),
        (-79.531, 2.21, 1.6516),
        (60.04, 4.78, 1.84666),  # 15
        (-471.92, d16, None),
        (0.0, d17, None),
        (51.091, 4.87, 1.713),
        (-251.359, 0.3, None),
        (47.464, 6.89, 1.497),  # 20
        (-53.831, 2.01, 1.56732),
        (28.508, d22, None),
        (-43.429, 2.11, 1.717),
        (-75.505, 0.53, None),
        (-64.92, 2.0, 1.717),  # 25
        (-71.657, 0.25, None),
        (48.497, 3.43, 1.6968),
        (76.999, 41.38, None),  # 28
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
