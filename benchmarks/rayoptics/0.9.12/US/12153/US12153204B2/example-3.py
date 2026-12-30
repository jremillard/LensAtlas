"""Endoscope objective, 7 elements, 1 to 0.987 mm, f/9 to 11.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.049  # no value depends on it

POSITIONS = {  # object distance, d10, d13
    1: (9.909, 0.635, 0.397),
    2: (3.963, 0.507, 0.525),
}


def rows(d10, d13):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (3.727, 0.347, 1.883),  # 1
        (1.531, 0.702, None),
        (6.02, 0.347, 1.90366),
        (1.511, 0.451, None),
        (-27.8141, 0.472, 1.83481),  # 5
        (2.6494, 1.382, 1.69895),
        (-2.227, 1.317, None),
        (0.0, 0.27, None),
        (-2.433, 0.75, 1.497),
        (-1.236, d10, None),  # 10
        (24.4857, 0.91, 1.53775),
        (-1.265, 0.396, 1.89286),
        (-2.1036, d13, None),
        (0.0, 3.171, 1.5592),
        (0.0, 0.297, 1.51633),  # 15
        (0.0, 0.05, None),  # 16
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
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))
