"""Endoscope objective with close focus by a moving lens group, f = 1.6 mm, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.073  # no value depends on it

POSITIONS = {  # object distance, d5, d7, d12, d13
    1: (12.0, 0.8472, 0.1553, 0.0, 0.0001288414),
    2: (2.5, 0.653, 0.3495, 0.0627, 8.54021e-05),
}


def rows(d5, d7, d12, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.4466, 1.883),  # 1
        (0.9795, 0.728, None),
        (3.8831, 2.058, 1.7725),
        (-2.2328, 0.0971, None),
        (0.0, d5, None),  # 5
        (0.0, 0.6019, 1.883),
        (-2.2328, d7, None),
        (-4.8539, 1.262, 1.6968),
        (-1.4018, 0.2718, 1.84666),
        (969.8029, 1.482, None),  # 10
        (0.0, 1.0, 1.52287),
        (0.0, d12, None),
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
print(json.dumps(out))
