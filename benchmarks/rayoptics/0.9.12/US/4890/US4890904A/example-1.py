"""Zoom lens, 16 elements, 36.1 to 204 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19, d30
    1: (1.1, 25.997, 10.283, 45.443229),
    2: (35.289, 3.0, 1.5, 83.440367),
}


def rows(d6, d13, d19, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (234.416, 2.4, 1.80518),  # 1
        (61.0, 2.161, None),
        (94.914, 7.0, 1.62041),
        (-404.399, 0.1, None),
        (51.921, 7.7, 1.6968),  # 5
        (-1137.695, d6, None),
        (271.485, 1.5, 1.83481),
        (24.146, 6.681, None),
        (-69.311, 1.5, 1.6968),
        (22.879, 5.5, 1.84666),  # 10
        (-194.725, 1.36, None),
        (-45.288, 1.5, 1.7725),
        (743.235, d13, None),
        (4092.828, 3.7, 1.48749),
        (-50.702, 0.1, None),  # 15
        (29.231, 6.1, 1.48749),
        (-160.443, 1.819, None),
        (-43.204, 1.5, 1.834),
        (-6989.747, d19, None),
        (25.909, 7.0, 1.56873),  # 20
        (-409.974, 0.5, None),
        (236.417, 1.5, 1.80518),
        (72.741, 3.563, None),
        (90.389, 1.5, 1.834),
        (20.468, 7.2, 1.54814),  # 25
        (-92.001, 0.535, None),
        (56.501, 3.9, 1.58267),
        (-244.088, 8.163, None),
        (-17.391, 1.7, 1.7725),
        (-28.809, d30, None),  # 30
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
