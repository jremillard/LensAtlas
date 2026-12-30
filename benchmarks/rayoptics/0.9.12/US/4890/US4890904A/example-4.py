"""Zoom lens, 17 elements, 36.06 to 203 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19, d31
    1: (1.23, 22.304, 15.502, 39.15949),
    2: (34.366, 3.17, 1.5, 80.353628),
}


def rows(d6, d13, d19, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (220.279, 2.4, 1.80518),  # 1
        (60.634, 1.98, None),
        (89.072, 6.87, 1.64),
        (-614.07, 0.1, None),
        (51.555, 7.8, 1.6968),  # 5
        (-2221.231, d6, None),
        (334.8, 1.5, 1.83481),
        (24.406, 6.93, None),
        (-64.7, 1.5, 1.6968),
        (22.5, 6.1, 1.84666),  # 10
        (-163.12, 1.46, None),
        (-41.075, 1.5, 1.804),
        (520.629, d13, None),
        (-540.0, 3.9, 1.48749),
        (-43.2, 0.1, None),  # 15
        (34.7, 7.1, 1.48749),
        (-65.5, 1.02, None),
        (-42.36, 1.5, 1.834),
        (-287.519, d19, None),
        (28.0, 5.7, 1.56873),  # 20
        (103.398, 0.1, None),
        (45.44, 6.5, 1.48749),
        (-68.597, 2.8, 1.80518),
        (-101.335, 1.41, None),
        (-1382.845, 2.3, 1.834),  # 25
        (17.287, 6.8, 1.54814),
        (-415.056, 0.55, None),
        (114.0, 5.0, 1.6727),
        (-114.0, 6.05, None),
        (-17.416, 1.7, 1.7725),  # 30
        (-28.53, d31, None),  # 31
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
