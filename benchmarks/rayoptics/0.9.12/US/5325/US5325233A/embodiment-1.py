"""Zoom lens, 10 elements, 82 to 196 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d10, d15, d19
    1: (1.7081, 13.4838, 24.1241, 19.9208, 44.382084),
    2: (21.0456, 13.354, 13.3204, 11.5168, 63.71456),
    3: (36.7911, 17.2532, 3.0445, 2.1481, 79.453561),
}


def rows(d4, d8, d10, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (48.464, 2.0, 1.80518),  # 1
        (35.624, 0.7, None),
        (37.996, 6.0, 1.5186),
        (-288.508, d4, None),
        (-578.364, 1.5, 1.7481),  # 5
        (25.355, 1.0, None),
        (26.777, 3.0, 1.71736),
        (87.319, d8, None),
        (-35.307, 1.5, 1.7481),
        (-56.44, d10, None),  # 10
        (0.0, 3.0, 1.65844),
        (-39.665, 0.2, None),
        (43.053, 5.0, 1.5186),
        (-33.994, 1.7, 1.80518),
        (-146.495, d15, None),  # 15
        (125.996, 3.5, 1.71736),
        (-36.572, 1.0, None),
        (-35.907, 1.5, 1.77279),
        (30.932, d19, None),  # 19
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
