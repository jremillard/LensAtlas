"""Zoom lens for an underwater camera, 9 elements, 20.6 to 34 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d19, d21
    1: (7.9672, 34.1678, 1.1021, 38.563),
    2: (18.9022, 17.6102, 6.7247, 38.563),
    3: (24.4123, 4.9839, 13.8409, 38.563),
}


def rows(d3, d9, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.0, 1.33306),  # 1
        (111.6, 20.0, 1.5168),
        (255.08, d3, None),
        (60.23, 3.0, 1.79668),
        (26.23, 15.0, None),  # 5
        (2180.836, 2.0, 1.77279),
        (38.846, 7.0, None),
        (40.565, 5.6, 1.71736),
        (100.316, d9, None),
        (49.471, 6.0, 1.66755),  # 10
        (-69.274, 2.2, None),
        (29.429, 5.5, 1.62041),
        (70.582, 2.0, None),
        (-35.2, 7.0, 1.80518),
        (37.948, 1.7, None),  # 15
        (-85.856, 4.0, 1.6968),
        (-37.179, 0.4, None),
        (327.07, 4.3, 1.7481),
        (-33.237, d19, None),
        (0.0, 1.3, 1.5168),  # 20
        (0.0, d21, None),  # 21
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
