"""Zoom lens, 10 elements, 36.342 to 78.007 mm, f/3.6 to 7.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d19
    1: (10.05, 10.028643),
    2: (4.7166, 27.631089),
    3: (1.3266, 51.664138),
}


def rows(d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (16.467, 2.95, 1.53172),  # 1
        (143.568, 1.3, None),
        (-60.0, 1.5, 1.84042),
        (25.691, 1.6, None),
        (-13.297, 2.0, 1.62588),  # 5
        (-27.309, 0.2, None),
        (324.686, 3.0, 1.7495),
        (-27.406, 0.2, None),
        (30.719, 4.0, 1.51454),
        (-9.917, 1.0, 1.86074),  # 10
        (-16.255, 1.63, None),
        (-181.309, 1.2, 1.86074),
        (-66.004, d13, None),
        (-33.624, 2.7, 1.80458),
        (-14.653, 1.75, None),  # 15
        (-12.501, 1.2, 1.834),
        (-49.501, 2.1, None),
        (-17.095, 1.3, 1.834),
        (-36.399, d19, None),  # 19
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
