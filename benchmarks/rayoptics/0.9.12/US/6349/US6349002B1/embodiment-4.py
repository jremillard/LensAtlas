"""Zoom lens, 7 elements, 7.2 to 13.7 mm, f/3.75 to 5.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.36  # no value depends on it

POSITIONS = {  # d3, d12, d16
    1: (18.26391, 1.27726, 4.064684),
    2: (12.23308, 5.09356, 4.064788),
    3: (8.04485, 10.13655, 4.064934),
}


def rows(d3, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (35.9002, 2.2, 1.84666),  # 1
        (205.6622, 1.0, 1.713),
        (9.3717, d3, None),
        (0.0, 0.8, None),
        (26.6714, 1.4, 1.62374),  # 5
        (-11.3111, 0.1, None),
        (5.2072, 1.4, 1.65844),
        (12.944, 1.2, None),
        (-24.391, 1.0, 1.84666),
        (5.4385, 0.8, None),  # 10
        (-8.564, 1.8, 1.744),
        (-6.2853, d12, None),
        (15.0853, 2.8, 1.58913),
        (-27.7208, 0.5, None),
        (0.0, 3.34, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
