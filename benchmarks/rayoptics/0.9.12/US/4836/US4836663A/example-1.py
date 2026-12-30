"""Zoom lens, 13 elements, 72.16 to 290 mm, f/4.1 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d15, d23
    1: (3.35, 29.81, 30.06, 53.083878),
    2: (35.36, 17.0, 10.85, 72.305479),
    3: (58.71, 3.0, 1.5, 81.661934),
}


def rows(d6, d12, d15, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (137.27, 4.9, 1.48749),  # 1
        (0.0, 0.1, None),
        (110.72, 7.93, 1.497),
        (-152.239, 0.98, None),
        (-164.79, 2.5, 1.80518),  # 5
        (-1169.882, d6, None),
        (533.0, 4.83, 1.80518),
        (-35.5, 1.5, 1.6968),
        (49.9, 3.45, None),
        (-43.195, 2.66, 1.71736),  # 10
        (-30.186, 1.5, 1.7725),
        (212.5, d12, None),
        (94.43, 6.97, 1.58913),
        (-27.02, 1.5, 1.80518),
        (-55.21, d15, None),  # 15
        (30.4, 4.93, 1.497),
        (166.61, 26.61, None),
        (47.79, 4.3, 1.5927),
        (-96.9, 1.89, None),
        (-31.885, 1.5, 1.834),  # 20
        (31.885, 1.86, None),
        (36.25, 5.25, 1.6727),
        (-261.584, d23, None),  # 23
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
