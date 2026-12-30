"""Zoom lens, 10 elements, 10.3 to 29.1 mm, f/2.5 to 2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.52  # no value depends on it

POSITIONS = {  # d5, d11, d12, d20, d22
    1: (0.79, 11.05, 1.67, 2.8, 4.379058),
    2: (6.84, 5.0, 0.72, 3.75, 4.380706),
    3: (10.54, 1.3, 3.87, 0.6, 4.380545),
}


def rows(d5, d11, d12, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (23.819, 1.2, 1.80518),  # 1
        (17.295, 3.8, 1.60311),
        (73.356, 0.15, None),
        (20.759, 2.8, 1.7725),
        (55.2, d5, None),  # 5
        (1809.437, 0.8, 1.83481),
        (7.259, 2.16, None),
        (-72.686, 0.8, 1.804),
        (32.827, 0.15, None),
        (11.764, 1.9, 1.84666),  # 10
        (20.831, d11, None),
        (0.0, d12, None),
        (67.738, 2.0, 1.834),
        (-19.127, 0.15, None),
        (6.988, 2.5, 1.62299),  # 15
        (69.322, 0.25, None),
        (-77.585, 2.6, 1.84666),
        (6.264, 1.95, None),
        (16.826, 2.0, 1.7725),
        (-23.952, d20, None),  # 20
        (0.0, 6.0, 1.51633),
        (0.0, d22, None),  # 22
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
