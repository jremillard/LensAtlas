"""Zoom lens, 17 elements, 4.60 to 64.40 mm, f/1.60. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.23  # no value depends on it

POSITIONS = {  # d8, d16, d19
    1: (0.98, 47.04, 1.68),
    2: (36.39, 7.92, 5.39),
    3: (46.42, 3.5, -0.22),
}


def rows(d8, d16, d19):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (-280.52378, 2.2, 1.84666),  # 1
        (95.72186, 5.37139, None),
        (129.29033, 10.08155, 1.48749),
        (-129.29033, 6.06658, None),
        (136.82598, 8.38271, 1.651597),  # 5
        (-177.38635, 0.2, None),
        (49.19551, 5.38151, 1.772499),
        (114.97449, d8, None),
        (84.41111, 0.8, 1.882997),
        (11.33433, 5.21397, None),  # 10
        (-43.1395, 0.7, 1.882997),
        (54.90768, 1.41261, None),
        (25.48191, 3.88495, 1.84666),
        (-46.51763, 0.19984, None),
        (-86.13469, 0.7, 1.834807),  # 15
        (74.51812, d16, None),
        (-24.76433, 0.6, 1.834),
        (42.27023, 1.8016, 1.92286),
        (-318.79066, d19, None),
        (0.0, 3.09512, None),  # 20
        (6259.58361, 3.60207, 1.698947),
        (-21.74167, 1.51333, None),
        (-169.043, 5.21654, 1.548141),
        (-12.79678, 0.75, 1.882997),
        (-1196.00951, 3.50013, None),  # 25
        (25.88573, 5.40539, 1.518229),
        (-62.86568, 17.47813, None),
        (120.462, 0.525, 1.84666),
        (18.14901, 1.38902, None),
        (22.95995, 4.8356, 1.518229),  # 30
        (-33.70951, 0.19994, None),
        (19.28181, 5.23666, 1.48749),
        (-130.19637, 4.725, None),
        (0.0, 21.0, 1.701536),
        (0.0, 6.75, 1.51633),  # 35
        (0.0, 5.7, None),  # 36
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
