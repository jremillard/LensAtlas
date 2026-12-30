"""Telephoto lens, 16 elements, 135 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d16, d18, d19, d21, d26
    1: (1e10, 3.31, 29.82, 0.99, 1.24, 21.46, 25.7),
    2: (330.67, 18.38, 14.75, 0.99, 1.24, 10.4, 36.76),
    3: (202.15, 32.13, 1.0, 0.99, 1.24, 0.99, 46.17),
}


def rows(d11, d16, d18, d19, d21, d26):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (195.488, 7.75, 1.48749),  # 1
        (-74.609, 5.03, None),
        (-61.101, 1.8, 1.801),
        (306.679, 1.32, None),
        (119.833, 7.31, 1.497),  # 5
        (-82.715, 0.49, None),
        (125.341, 3.48, 1.7495),
        (-5142.737, 0.49, None),
        (56.007, 1.39, 1.83481),
        (34.363, 8.77, 1.48749),  # 10
        (760.172, d11, None),
        (-219.686, 1.49, 1.7725),
        (58.523, 5.02, None),
        (-102.231, 2.2, 1.6516),
        (60.965, 4.81, 1.84666),  # 15
        (-546.173, d16, None),
        (-3134.02, 2.9, 1.63854),
        (-112.421, d18, None),
        (0.0, d19, None),
        (-781.481, 1.49, 1.53172),  # 20
        (167.387, d21, None),
        (46.777, 6.18, 1.72916),
        (-270.493, 0.27, None),
        (47.646, 7.63, 1.497),
        (-49.702, 1.6, 1.56732),  # 25
        (25.053, d26, None),
        (-38.414, 1.6, 1.60342),
        (-76.024, 0.25, None),
        (42.858, 3.14, 1.72916),
        (59.608, 46.01, None),  # 30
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
