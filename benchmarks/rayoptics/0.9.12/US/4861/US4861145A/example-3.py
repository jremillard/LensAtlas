"""Zoom lens, 14 elements, 36 to 131 mm, f/4.58 to 5.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d20, d24, d26
    1: (1.097, 22.412, 5.438, 8.905, 32.795308),
    2: (14.969, 11.579, 2.24, 17.549, 35.62438),
    3: (29.714, 2.538, 1.083, 19.774, 37.882353),
}


def rows(d5, d12, d20, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (148.311, 1.32, 1.84666),  # 1
        (61.973, 6.16, 1.62299),
        (-222.055, 0.2, None),
        (37.155, 4.0, 1.62041),
        (69.283, d5, None),  # 5
        (66.906, 1.32, 1.755),
        (14.857, 6.0, None),
        (-43.768, 1.22, 1.64),
        (203.394, 0.1, None),
        (21.662, 6.0, 1.5927),  # 10
        (-17.542, 1.0, 1.72916),
        (59.207, d12, None),
        (52.349, 2.45, 1.6968),
        (-213.731, 0.21, None),
        (18.574, 3.33, 1.64),  # 15
        (87.93, 1.4, None),
        (-42.002, 3.68, 1.6727),
        (27.167, 1.2, None),
        (98.708, 4.57, 1.5168),
        (-25.829, d20, None),  # 20
        (37.758, 5.0, 1.54072),
        (-23.442, 2.0, None),
        (-18.51, 1.5, 1.834),
        (-71.031, d24, None),
        (-19.923, 2.49, 1.8042),  # 25
        (-27.124, d26, None),  # 26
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
