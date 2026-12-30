"""Endoscope objective, 6 elements, 1.447 to 1.463 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.072  # no value depends on it

POSITIONS = {  # object distance, d2, d11
    1: (60.0, 0.46428, 0.35271),
    2: (30.0, 0.36632, 0.45067),
}


def rows(d2, d11):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3, 1.77066),  # 1
        (0.0, d2, None),
        (0.0, 0.3, 1.79192),
        (0.888, 0.2945, None),
        (6.2538, 0.7075, 1.93429),  # 5
        (-3.2553, 0.0622, None),
        (0.0, 0.0, None),
        (0.0, 0.4, 1.51825),
        (0.0, 0.0979, None),
        (-3.4961, 0.7874, 1.88815),  # 10
        (-1.558, d11, None),
        (12.1963, 1.0302, 1.69979),
        (-1.3299, 0.35, 1.93429),
        (-4.9364, 0.08, None),
        (4.8295, 0.6, 1.59143),  # 15
        (0.0, 0.8, 1.51825),
        (0.0, 1.3, 1.51825),
        (0.0, 0.02, 1.5119),
        (0.0, 0.4, 1.6135),  # 19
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
