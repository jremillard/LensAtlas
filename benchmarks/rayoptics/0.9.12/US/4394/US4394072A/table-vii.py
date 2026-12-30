"""Zoom lens, 11 elements, 79.816 to 199.513 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d7, d10, d19
    1: (1.404, 18.355, 30.487, 65.19),
    2: (26.881, 5.531, 17.836, 65.19),
    3: (40.315, 8.931, 1.0, 65.19),
}


def rows(d5, d7, d10, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (78.528, 3.5, 1.785),  # 1
        (50.985, 11.6, 1.517),
        (-271.843, 0.35, None),
        (80.093, 4.0, 1.51),
        (106.058, d5, None),  # 5
        (-125.522, 1.5, 1.517),
        (54.778, d7, None),
        (-84.673, 1.5, 1.589),
        (30.794, 3.0, 1.785),
        (72.23, d10, None),  # 10
        (121.524, 4.0, 1.517),
        (-128.412, 0.2, None),
        (38.478, 6.2, 1.517),
        (-43.29, 1.5, 1.785),
        (-608.956, 20.194, None),  # 15
        (-559.111, 6.0, 1.785),
        (-56.639, 14.265, None),
        (-26.39, 1.5, 1.785),
        (-50.872, d19, None),  # 19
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
