"""Telephoto lens, 13 elements, 195 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d16, d23
    1: (1e10, 4.2055, 13.1103, 57.876667),
    2: (1681.4, 13.3625, 3.9533, 57.779367),
}


def rows(d11, d16, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (139.937, 14.0, 1.44679),  # 1
        (-1455.324, 0.3, None),
        (130.503, 18.0, 1.44679),
        (-317.488, 4.0, 1.5168),
        (184.98, 0.3, None),  # 5
        (88.964, 16.0, 1.44679),
        (-1042.781, 4.0, 1.5168),
        (171.068, 27.0, None),
        (69.668, 3.0, 1.61266),
        (33.038, 17.0, 1.49782),  # 10
        (215.342, d11, None),
        (112.059, 3.0, 1.67025),
        (49.241, 9.0, None),
        (-98.743, 6.0, 1.80454),
        (-38.09, 3.0, 1.64),  # 15
        (52.817, d16, None),
        (0.0, 1.2, None),
        (97.182, 5.0, 1.77279),
        (-115.042, 3.5, None),
        (-40.783, 3.0, 1.75692),  # 20
        (-85.521, 5.0, None),
        (-459.644, 5.0, 1.64),
        (-51.425, d23, None),  # 23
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
print(json.dumps(out))
