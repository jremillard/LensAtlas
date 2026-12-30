"""Zoom lens, 10 elements, 105 to 135 mm, f/2.8 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d19
    1: (18.5, 39.568934),
    2: (1.2, 87.590748),
}


def rows(d12, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (96.994, 3.9, 1.7725),  # 1
        (-281.792, 7.18, None),
        (32.782, 3.17, 1.834),
        (58.958, 4.24, None),
        (754.691, 1.5, 1.80518),  # 5
        (29.873, 9.49, None),
        (-22.532, 1.8, 1.64769),
        (-49.21, 8.11, 1.7725),
        (-30.769, 0.15, None),
        (163.697, 4.15, 1.734),  # 10
        (-63.53, 1.0, None),
        (0.0, d12, None),
        (297.899, 2.66, 1.74077),
        (-109.67, 0.28, None),
        (-389.226, 1.5, 1.883),  # 15
        (21.123, 4.5, 1.5927),
        (72.214, 8.38, None),
        (30.786, 3.0, 1.51633),
        (45.179, d19, None),  # 19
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
print(json.dumps(out))
