"""Zoom lens for a projector, telecentric to the panel, 6 elements, 76 to 111 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d6, d10, d12, d13
    1: (49.5327, 17.72562, 5.2085, 0.1, 37.2096, 231.6704),
    2: (48.03719, 13.38555, 18.25409, 0.29718, 29.8024, 231.0945),
    3: (46.75845, 9.48172, 30.17917, 0.41755, 22.9395, 230.752),
    4: (45.74699, 6.05585, 41.00009, 0.49469, 16.3677, 230.6389),
    5: (45.0, 3.0532, 51.1668, 0.5564, 10.0, 230.4158),
}


def rows(d4, d6, d10, d12, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (2192.98402, 4.332397104, 1.588497),  # 1
        (-57.43703613, 0.1, None),
        (81.95768716, 4.395227763, 1.529493),
        (-217.3088058, d4, None),
        (-550.948903, 3.189600097, 1.629112),  # 5
        (96.3860549, d6, None),
        (-24.02987916, 10.0, 1.755201),
        (232.3916239, 2.498801769, None),
        (-94.69522482, 5.707569444, 1.633003),
        (-35.72071091, d10, None),  # 10
        (189.2260616, 10.0, 1.698835),
        (-45.01754526, d12, None),
        (0.0, d13, None),  # 13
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
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table)
out["f_4"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table)
out["f_5"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_5"] = focus(lens)
print(json.dumps(out))
