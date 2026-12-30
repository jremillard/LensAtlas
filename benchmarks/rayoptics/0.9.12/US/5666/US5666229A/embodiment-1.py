"""Zoom lens, 10 elements, 38.68 to 110.059 mm, f/3.8 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9, d13, d19
    1: (2.7116, 5.3867, 3.9091, 12.9295, 9.575516),
    2: (8.7329, 3.5117, 5.7841, 6.9082, 25.289839),
    3: (13.8183, 1.6367, 7.6591, 1.8229, 54.102459),
}


def rows(d4, d7, d9, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (40.7433, 1.625, 1.80518),  # 1
        (25.6137, 0.625, None),
        (22.6914, 3.5, 1.5168),
        (-308.3136, d4, None),
        (-22.3683, 1.25, 1.77279),  # 5
        (25.0827, 2.875, 1.71736),
        (-262.0983, d7, None),
        (-118.9653, 2.0, 1.6935),
        (-28.331, d9, None),
        (0.0, 1.875, None),  # 10
        (29.9822, 3.75, 1.5186),
        (-12.5528, 1.5, 1.80384),
        (-21.7448, d13, None),
        (-33.5961, 2.75, 1.7552),
        (-21.3898, 1.875, None),  # 15
        (-68.8834, 1.5, 1.7481),
        (-369.8288, 4.125, None),
        (-15.2111, 1.5, 1.713),
        (-392.9018, d19, None),  # 19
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
