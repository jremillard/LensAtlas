"""Lens with several focus positions, 9 elements, 123.03 to 104.87 mm, f/4 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d17
    1: (1e10, 2.5, 76.03517),
    2: (169.4631, 49.75, 91.78272),
}


def rows(d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (65.353, 5.41, 1.7859),  # 1
        (176.02, 4.02, None),
        (31.062, 6.23, 1.618),
        (63.828, 2.1, 1.54072),
        (19.647, 16.97, None),  # 5
        (-1007.822, 3.67, 1.48749),
        (-42.408, 2.76, None),
        (-23.979, 3.55, 1.64769),
        (-697.904, 8.3, 1.734),
        (-28.071, 1.5, None),  # 10
        (0.0, d11, None),
        (246.75, 2.1, 1.7725),
        (53.994, 2.84, None),
        (6417.361, 2.3, 1.6779),
        (179.504, 16.32, None),  # 15
        (99.063, 5.0, 1.7859),
        (-448.262, d17, None),  # 17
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
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
