"""Zoom projection lens, 14 elements, 106 to 214 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = 10000.0  # of the object

POSITIONS = {  # d5, d10, d12, d17, d28
    1: (3.82, 34.14, 7.54, 110.0, 21.8),
    2: (43.31, 1.96, 0.23, 110.0, 21.8),
}


def rows(d5, d10, d12, d17, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (287.387, 4.0, 1.699),  # 1
        (110.676, 12.5, 1.4875),
        (-459.845, 0.2, None),
        (89.755, 11.0, 1.5168),
        (487.576, d5, None),  # 5
        (147.927, 2.6, 1.713),
        (50.321, 30.0, None),
        (-71.063, 1.8, 1.5891),
        (49.941, 8.0, 1.6889),
        (-971.484, d10, None),  # 10
        (-128.515, 2.0, 1.4875),
        (458.497, d12, None),
        (232.338, 5.0, 1.6477),
        (-120.304, 0.2, None),
        (33.945, 7.0, 1.5407),  # 15
        (-377.44, 3.2, 1.8061),
        (36.901, d17, None),
        (2477.855, 17.0, 1.4565),
        (-122.231, 0.2, None),
        (413.36, 17.0, 1.4565),  # 20
        (-171.183, 0.3, None),
        (248.42, 15.5, 1.4565),
        (-248.42, 1.5, None),
        (-204.221, 4.0, 1.7283),
        (5491.288, 5.0, None),  # 25
        (0.0, 110.0, 1.5168),
        (0.0, 185.0, 1.5152),
        (0.0, d28, None),  # 28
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
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
print(json.dumps(out))
