"""Zoom lens, 16 elements, 97 to 41 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d15, d33
    1: (74.712, 4.0, 8.0, 7.932473),
    2: (37.742, 43.688, 5.281, 7.932733),
    3: (1.0, 83.377, 2.335, 7.930907),
}


def rows(d5, d11, d15, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (304.404, 4.0, 1.80518),  # 1
        (140.694, 8.8, 1.62041),
        (-3431.591, 0.3, None),
        (132.133, 5.0, 1.62041),
        (321.056, d5, None),  # 5
        (140.03, 2.5, 1.5817),
        (32.322, 15.0, None),
        (-149.16, 2.0, 1.5817),
        (70.205, 0.3, None),
        (50.317, 4.5, 1.77551),  # 10
        (175.619, d11, None),
        (-59.927, 1.5, 1.5817),
        (88.403, 2.0, None),
        (74.01, 3.0, 1.7495),
        (117.591, d15, None),  # 15
        (-530.287, 4.0, 1.6968),
        (-76.33, 0.3, None),
        (86.227, 7.5, 1.62041),
        (-41.334, 1.5, 1.70154),
        (-149.495, 0.0, None),  # 20
        (0.0, 0.3, None),
        (29.544, 2.0, 1.5168),
        (27.906, 69.0, None),
        (-74.12, 10.0, 1.497),
        (-32.807, 1.5, None),  # 25
        (-32.123, 2.8, 1.7495),
        (-70.954, 0.3, None),
        (6887.527, 6.5, 1.497),
        (-76.053, 0.3, None),
        (106.272, 6.5, 1.497),  # 30
        (-194.921, 5.0, None),
        (0.0, 97.0, 1.5168),
        (0.0, d33, None),  # 33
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
