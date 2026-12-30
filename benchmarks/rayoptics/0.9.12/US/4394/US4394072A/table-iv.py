"""Zoom lens, 10 elements, 80.017 to 200.044 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d11, d18
    1: (2.538, 17.752, 34.988, 76.56),
    2: (31.234, 4.0, 20.043, 76.56),
    3: (45.463, 8.315, 1.5, 76.56),
}


def rows(d6, d8, d11, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (82.993, 3.5, 1.785),  # 1
        (53.332, 0.506, None),
        (52.534, 8.0, 1.517),
        (-689.814, 0.35, None),
        (127.303, 4.0, 1.517),  # 5
        (296.8, d6, None),
        (-136.062, 1.5, 1.517),
        (72.268, d8, None),
        (-110.011, 1.5, 1.72),
        (25.693, 4.0, 1.762),  # 10
        (108.283, d11, None),
        (32.691, 8.0, 1.531),
        (-24.326, 1.5, 1.785),
        (-116.54, 13.483, None),
        (161.822, 5.446, 1.785),  # 15
        (-42.92, 9.919, None),
        (-23.606, 1.5, 1.785),
        (-81.128, d18, None),  # 18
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
