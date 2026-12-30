"""Zoom lens, 8 elements, 17.8 to 9.2 mm, f/1.65 to 1.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d19
    1: (11.726, 2.6, 0.008203913),
    2: (6.18, 7.304, 0.008384232),
    3: (1.0, 9.574, 0.008592794),
}


def rows(d4, d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (25.886, 1.2, 1.80518),  # 1
        (16.437, 1.55, None),
        (20.247, 3.8, 1.6968),
        (-81.416, d4, None),
        (-47.194, 0.9, 1.6968),  # 5
        (7.676, 1.4, None),
        (8.472, 2.5, 1.80518),
        (11.395, d8, None),
        (0.0, 1.6, None),
        (-42.162, 2.2, 1.7725),  # 10
        (-13.321, 0.1, None),
        (8.173, 2.8, 1.7725),
        (-78.403, 0.6, None),
        (-23.791, 3.4, 1.80518),
        (6.337, 2.1, None),  # 15
        (14.63, 3.1, 1.78831),
        (-15.984, 1.5, None),
        (0.0, 8.5, 1.5168),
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
