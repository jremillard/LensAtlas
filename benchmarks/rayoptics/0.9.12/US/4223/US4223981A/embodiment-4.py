"""Zoom lens, 12 elements, 80 to 200 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21
    1: (4.621, 32.186, 16.079, 42.61803),
    2: (29.605, 20.238, 3.043, 41.371647),
    3: (45.406, 1.346, 6.134, 38.358138),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (104.89, 1.65, 1.7552),  # 1
        (59.03, 6.85, 1.61375),
        (-1109.13, 0.12, None),
        (144.5, 4.0, 1.5168),
        (1017.259, d5, None),  # 5
        (-280.0, 3.4, 1.7552),
        (-39.06, 0.9, 1.5168),
        (52.03, 4.1, None),
        (-39.5, 1.1, 1.58913),
        (126.63, d10, None),  # 10
        (171.444, 4.15, 1.62041),
        (-32.52, 0.9, 1.7552),
        (-67.311, d13, None),
        (38.04, 5.3, 1.5168),
        (795.392, 1.0, None),  # 15
        (-165.9, 2.0, 1.7495),
        (-1158.259, 55.8, None),
        (-23.2, 2.4, 1.713),
        (-37.916, 0.2, None),
        (67.838, 5.3, 1.51823),  # 20
        (-166.027, d21, None),  # 21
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
