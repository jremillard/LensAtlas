"""Zoom lens, 8 elements, 16.78 to 27 mm, f/3.6 to 4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.84  # no value depends on it

POSITIONS = {  # d6, d17
    1: (17.53, 40.50367),
    2: (10.97, 45.552751),
    3: (4.23, 53.895548),
}


def rows(d6, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (130.067, 1.5, 1.7725),  # 1
        (13.724, 9.16, None),
        (-76.652, 1.5, 1.804),
        (28.591, 0.1, None),
        (22.385, 10.2, 1.71736),  # 5
        (-112.571, d6, None),
        (0.0, 1.2, None),
        (87.421, 2.19, 1.64769),
        (-51.177, 0.1, None),
        (18.89, 3.24, 1.48749),  # 10
        (-42.356, 0.55, None),
        (-24.801, 6.75, 1.834),
        (-38.928, 0.2, None),
        (-518.306, 1.5, 1.80518),
        (21.727, 1.42, None),  # 15
        (165.986, 2.77, 1.6516),
        (-24.258, d17, None),  # 17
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
