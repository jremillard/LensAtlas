"""Zoom lens for a compact camera, 10 elements, 38.7915 to 110.49 mm, f/3.9 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d9, d13, d19
    1: (2.6847, 5.9634, 1.2558, 14.0707, 9.3281),
    2: (15.2484, 1.507, 5.7123, 1.507, 52.484),
}


def rows(d3, d7, d9, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (65.46, 3.893, 1.5186),  # 1
        (-38.4022, 1.507, 1.86074),
        (-67.271, d3, None),
        (-22.0553, 1.256, 1.77279),
        (33.7444, 0.879, None),  # 5
        (26.5267, 1.884, 1.86074),
        (177.2058, d7, None),
        (67.5377, 1.758, 1.5186),
        (-34.0631, d9, None),
        (0.0, 1.884, None),  # 10
        (40.6944, 3.265, 1.5186),
        (-12.2981, 1.507, 1.80518),
        (-24.0237, d13, None),
        (-255.2574, 2.888, 1.80518),
        (-27.2559, 1.322, None),  # 15
        (-35.5307, 1.381, 1.84042),
        (-237.2884, 4.078, None),
        (-15.5029, 1.507, 1.77279),
        (-294.6632, d19, None),  # 19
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
