"""Zoom lens, 9 elements, 36 to 102 mm, f/3.7 to 10.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (15.561, 4.325644),
    2: (8.047, 22.012511),
    3: (1.488, 65.748982),
}


def rows(d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (29.2, 2.3, 1.60342),  # 1
        (42.497, 2.9, None),
        (-23.729, 7.9, 1.84042),
        (-4198.277, 0.2, None),
        (24.144, 2.4, 1.79631),  # 5
        (12.587, 8.4, 1.53996),
        (-29.02, 0.2, None),
        (33.777, 1.8, 1.5186),
        (-240.696, 0.96, None),
        (0.0, 1.2, None),  # 10
        (213.5, 1.2, 1.50137),
        (-121.178, d12, None),
        (-43.617, 3.0, 1.79668),
        (-21.917, 1.65, None),
        (-30.547, 1.2, 1.80411),  # 15
        (-800.0, 6.3, None),
        (-13.485, 1.2, 1.59319),
        (-43.08, d18, None),  # 18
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
