"""Zoom lens, 13 elements, 72.17 to 290 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d15, d23
    1: (3.0, 31.06, 29.07, 46.853638),
    2: (35.08, 17.76, 10.29, 65.623522),
    3: (58.63, 3.0, 1.5, 74.37019),
}


def rows(d6, d12, d15, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (150.791, 4.9, 1.48749),  # 1
        (0.0, 0.1, None),
        (108.03, 7.93, 1.497),
        (-140.383, 0.98, None),
        (-149.093, 2.5, 1.80518),  # 5
        (-705.598, d6, None),
        (491.235, 4.83, 1.80518),
        (-35.704, 1.5, 1.6968),
        (50.638, 3.45, None),
        (-44.613, 2.66, 1.71736),  # 10
        (-32.826, 1.5, 1.7725),
        (194.756, d12, None),
        (82.598, 6.97, 1.58913),
        (-27.135, 1.5, 1.80518),
        (-58.329, d15, None),  # 15
        (36.264, 4.48, 1.51633),
        (332.029, 31.85, None),
        (47.892, 4.3, 1.57845),
        (-97.482, 1.64, None),
        (-34.935, 1.5, 1.7859),  # 20
        (30.574, 1.74, None),
        (33.154, 5.18, 1.60342),
        (1524.199, d23, None),  # 23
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
