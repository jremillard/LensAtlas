"""Zoom lens, 12 elements, 72.099 to 203.691 mm, f/4.12 to 5.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d20
    1: (3.087, 23.131, 41.175),
    2: (22.908, 13.936, 44.868),
    3: (31.729, 2.105, 62.197),
}


def rows(d3, d8, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (49.952, 1.4, 1.80518),  # 1
        (35.226, 6.6, 1.5168),
        (-250.496, d3, None),
        (-71.5, 1.0, 1.6968),
        (21.112, 3.5, 1.80518),  # 5
        (55.05, 2.6, None),
        (-54.597, 1.0, 1.60311),
        (276.201, d8, None),
        (105.24, 4.1, 1.48749),
        (-41.573, 0.3, None),  # 10
        (33.408, 3.2, 1.48749),
        (217.507, 0.3, None),
        (71.381, 4.1, 1.48749),
        (-42.445, 1.0, 1.80518),
        (417.237, 25.0, None),  # 15
        (145.651, 1.0, 1.744),
        (24.411, 4.0, 1.5927),
        (-33.86, 5.8, None),
        (-22.841, 1.0, 1.6968),
        (-837.832, d20, None),  # 20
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
