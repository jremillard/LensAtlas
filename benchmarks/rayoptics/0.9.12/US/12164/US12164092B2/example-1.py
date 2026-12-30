"""Zoom lens, 22 elements, 103 to 388.01 mm, f/4.62 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d19, d20, d25, d32, d36, d40
    1: (1.5, 38.436, 4.467, 5.5, 8.903, 15.818, 9.332, 54.094086),
    2: (50.5, 20.665, 15.688, 12.051, 5.697, 12.443, 5.366, 64.599428),
    3: (81.5, 1.5, 15.011, 31.892, 2.476, 1.5, 1.339, 82.785956),
}


def rows(d6, d14, d19, d20, d25, d32, d36, d40):
    """Surfaces 1 to 40: radius (0 is flat), thickness, index."""
    return [
        (136.3738, 5.902, 1.59349),  # 1
        (684.8851, 0.1, None),
        (133.5429, 2.7, 1.65412),
        (67.4672, 1.053, None),
        (67.2959, 11.16, 1.43385),  # 5
        (-5760.2693, d6, None),
        (292.6765, 2.683, 1.75575),
        (-198.8463, 1.4, 1.8044),
        (151.5821, 3.436, None),
        (-163.8339, 1.4, 1.713),  # 10
        (41.9292, 3.317, 1.90366),
        (90.8103, 2.468, None),
        (206.9706, 1.4, 1.48749),
        (88.4713, d14, None),
        (89.7023, 4.58, 1.43384),  # 15
        (-90.0386, 0.154, None),
        (64.6593, 4.63, 1.5168),
        (-174.8323, 1.3, 1.834),
        (179.5428, d19, None),
        (0.0, d20, None),  # 20
        (-43.0275, 1.594, 1.80518),
        (-80.2192, 1.11, None),
        (-200.2428, 1.3, 1.603),
        (28.6704, 5.593, 1.72342),
        (-1035.5903, d25, None),  # 25
        (-122.1352, 2.796, 1.95375),
        (-46.5904, 0.311, None),
        (102.1311, 5.924, 1.5186),
        (-30.4307, 1.3, 1.85478),
        (-199.0978, 0.15, None),  # 30
        (52.2786, 2.363, 1.801),
        (124.6585, d32, None),
        (62.2062, 1.3, 1.883),
        (27.0561, 3.577, None),
        (-116.3208, 2.165, 1.78472),  # 35
        (-50.94, d36, None),
        (-56.7574, 1.3, 1.755),
        (62.6511, 1.197, None),
        (46.715, 3.286, 1.6727),
        (-651.0844, d40, None),  # 40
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
