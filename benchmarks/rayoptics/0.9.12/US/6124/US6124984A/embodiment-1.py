"""Camera lens, 7 elements, 6.15 to 17.5 mm, f/3.89 to 7.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.31  # no value depends on it

POSITIONS = {  # d3, d12, d16
    1: (11.9077, 1.8955, 0.999684),
    2: (3.5586, 7.6207, 0.999523),
    3: (0.8, 13.0033, 0.999573),
}


def rows(d3, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (473.7284, 0.8, 1.713),  # 1
        (7.5834, 1.5, 1.84666),
        (10.7996, d3, None),
        (4.4943, 1.05, 1.6516),
        (17.4628, 0.1, None),  # 5
        (5.2089, 1.05, 1.62041),
        (758.6627, 0.3, None),
        (0.0, 1.0, None),
        (-5.1845, 0.8, 1.79504),
        (3.8581, 1.146, None),  # 10
        (20.6146, 1.4, 1.744),
        (-8.1272, d12, None),
        (15.6141, 1.5, 1.7725),
        (-14.226, 0.5, None),
        (0.0, 3.05, 1.5168),  # 15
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
