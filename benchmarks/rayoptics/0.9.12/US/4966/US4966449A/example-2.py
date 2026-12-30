"""Telephoto lens, 9 elements, 400 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d17
    1: (1e10, 4.7, 78.224347),
    2: (2552.5, 31.53, 51.394347),
}


def rows(d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (97.419, 10.6, 1.497),  # 1
        (0.0, 0.8, None),
        (88.86, 7.2, 1.497),
        (192.038, 35.1, None),
        (-1334.632, 3.5, 1.8061),  # 5
        (72.926, 2.0, None),
        (61.327, 5.6, 1.497),
        (265.074, 53.4, None),
        (72.591, 4.2, 1.5927),
        (-45.428, 2.1, 1.804),  # 10
        (193.949, d11, None),
        (-3804.516, 2.8, 1.5927),
        (-57.441, 3.6, None),
        (-55.952, 2.2, 1.804),
        (68.333, 28.28, None),  # 15
        (81.332, 3.2, 1.64769),
        (327.683, d17, None),  # 17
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
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
