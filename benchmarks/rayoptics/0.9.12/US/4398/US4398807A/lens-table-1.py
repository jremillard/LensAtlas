"""Zoom lens, 12 elements, 75.024 to 150.086 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21
    1: (1.85, 24.364, 8.146, 40.165484),
    2: (17.227, 14.502, 2.631, 40.176843),
    3: (28.101, 0.555, 5.706, 40.197734),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (120.6, 5.1, 1.62041),  # 1
        (-262.5, 0.2, None),
        (98.38, 5.7, 1.62041),
        (-173.84, 1.6, 1.7552),
        (215.5, d5, None),  # 5
        (-163.222, 3.7, 1.7847),
        (-40.083, 1.2, 1.5168),
        (54.0, 3.8, None),
        (-42.0, 1.2, 1.62041),
        (124.706, d10, None),  # 10
        (135.9, 5.3, 1.62041),
        (-30.776, 1.1, 1.7552),
        (-66.99, d13, None),
        (33.75, 4.7, 1.62041),
        (133.032, 1.0, None),  # 15
        (-462.32, 2.1, 1.7552),
        (637.0, 42.0, None),
        (-19.704, 2.0, 1.7495),
        (-28.653, 0.3, None),
        (77.683, 3.9, 1.62588),  # 20
        (-419.799, d21, None),  # 21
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
