"""Zoom lens, 11 elements, 39 to 112 mm, f/4.2 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d9, d15, d21
    1: (2.0053, 3.8056, 3.6014, 15.1344, 9.880532),
    2: (11.543, 5.0756, 2.3314, 4.8474, 37.048962),
    3: (15.3403, 6.3456, 1.0614, 1.7994, 50.652957),
}


def rows(d3, d7, d9, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (35.6272, 4.0, 1.5186),  # 1
        (-43.3114, 1.2, 1.86074),
        (-79.8455, d3, None),
        (-33.0774, 1.0, 1.77279),
        (16.5509, 1.0, None),  # 5
        (16.1209, 2.6, 1.7552),
        (425.618, d7, None),
        (-31.2898, 1.0, 1.77279),
        (-94.1417, d9, None),
        (0.0, 1.5, None),  # 10
        (229.3726, 1.8, 1.62041),
        (-37.7064, 0.1, None),
        (29.2488, 3.3, 1.5186),
        (-11.2452, 1.0, 1.80518),
        (-20.944, d15, None),  # 15
        (-99.2788, 3.0, 1.80518),
        (-21.1513, 0.6, None),
        (-31.5989, 1.0, 1.84042),
        (-246.0545, 4.2, None),
        (-13.5005, 1.5, 1.77279),  # 20
        (-95.5859, d21, None),  # 21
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
