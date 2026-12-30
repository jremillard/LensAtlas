"""Camera lens, 9 elements, 59.2 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d13, d17, d19
    1: (1e10, 3.6709, 1.0453, 34.9979, 0.999893),
    2: (152.221, 9.5974, 12.0208, 53.1834, 0.999806),
    3: (94.2252, 3.67, 39.0369, 52.732, 0.999662),
}


def rows(d6, d13, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (74.46, 4.8, 1.7725),  # 1
        (-342.785, 0.1, None),
        (27.711, 3.36, 1.883),
        (47.168, 4.428, None),
        (120.036, 1.05, 1.68893),  # 5
        (22.912, d6, None),
        (0.0, 3.75, None),
        (-23.071, 1.5, 1.80518),
        (86.255, 4.5, 1.58144),
        (-63.297, 5.26, 1.883),  # 10
        (-34.74, 0.1, None),
        (139.071, 3.32, 1.83481),
        (-53.652, d13, None),
        (-100.523, 4.23, 1.92286),
        (-47.527, 4.8, None),  # 15
        (-38.705, 1.2, 1.92286),
        (-77.326, d17, None),
        (0.0, 3.0, 1.5168),
        (0.0, d19, None),  # 19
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
