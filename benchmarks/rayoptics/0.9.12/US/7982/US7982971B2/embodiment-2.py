"""Zoom lens, 17 elements, 4.20 to 50.40 mm, f/1.60 to 1.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.21  # no value depends on it

POSITIONS = {  # d8, d16, d19
    1: (1.07, 52.48, 1.7),
    2: (38.68, 10.53, 6.04),
    3: (50.49, 1.19, 3.56),
}


def rows(d8, d16, d19):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (-661.56817, 2.2, 1.84666),  # 1
        (93.63791, 6.25604, None),
        (131.92925, 11.98501, 1.43387),
        (-131.92925, 6.4637, None),
        (137.77074, 7.17227, 1.5924),  # 5
        (-443.82912, 0.2, None),
        (60.64315, 7.76509, 1.816),
        (241.42781, d8, None),
        (163.80936, 0.8, 1.882997),
        (12.12689, 5.63939, None),  # 10
        (-47.68675, 0.7, 1.882997),
        (56.34539, 1.58223, None),
        (27.31755, 4.57329, 1.84666),
        (-35.82783, 0.19979, None),
        (-79.93199, 0.7, 1.834),  # 15
        (52.89552, d16, None),
        (-24.65293, 0.6, 1.834),
        (44.61161, 1.68242, 1.92286),
        (-292.1937, d19, None),
        (0.0, 3.09507, None),  # 20
        (6256.61087, 3.59432, 1.698947),
        (-21.88155, 1.50922, None),
        (-155.27028, 5.1784, 1.548141),
        (-12.86446, 0.75, 1.882997),
        (-780.13607, 3.50009, None),  # 25
        (26.08531, 5.34296, 1.518229),
        (-64.05592, 18.36906, None),
        (113.65935, 0.525, 1.84666),
        (18.19822, 1.37301, None),
        (23.06662, 4.709, 1.518229),  # 30
        (-34.35748, 0.19995, None),
        (18.89124, 5.27642, 1.48749),
        (-141.08187, 4.725, None),
        (0.0, 21.0, 1.701536),
        (0.0, 6.75, 1.51633),  # 35
        (0.0, 5.24, None),  # 36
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
