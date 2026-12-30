"""Zoom lens, 12 elements, 72.36 to 192.75 mm, f/3.63 to 4.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d21
    1: (1.83, 24.99, 44.703587),
    2: (29.12, 14.47, 48.597127),
    3: (41.77, 1.21, 61.577211),
}


def rows(d3, d10, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (84.454, 2.79, 1.7618),  # 1
        (44.742, 11.52, 1.61484),
        (-302.267, d3, None),
        (-191.874, 2.22, 1.8061),
        (92.941, 3.54, None),  # 5
        (-58.921, 1.75, 1.691),
        (40.96, 4.89, 1.80518),
        (-179.977, 2.09, None),
        (-149.759, 1.7, 1.7725),
        (202.1, d10, None),  # 10
        (207.561, 3.59, 1.741),
        (-95.254, 0.1, None),
        (52.147, 6.75, 1.51633),
        (-60.379, 1.99, 1.7847),
        (156.566, 0.32, None),  # 15
        (36.682, 4.81, 1.51633),
        (148.45, 29.48, None),
        (72.375, 6.66, 1.60342),
        (-76.106, 5.1, None),
        (-26.885, 1.74, 1.7725),  # 20
        (-182.444, d21, None),  # 21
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
