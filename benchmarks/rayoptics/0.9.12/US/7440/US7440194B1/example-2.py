"""Projection zoom lens, 12 elements in five groups. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d14, d21, d29
    1: (13.702, 15.406, 0.21, 0.2, 1.0),
    2: (7.957, 13.641, 3.281, 3.446, 1.0),
}


def rows(d6, d10, d14, d21, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (82.072, 4.916, 1.7023),  # 1
        (-1344.621, 0.17, None),
        (63.239, 1.8, 1.5131),
        (22.918, 8.968, None),
        (-64.557, 1.8, 1.6315),  # 5
        (32.077, d6, None),
        (-153.501, 7.0, 1.6807),
        (-49.356, 0.17, None),
        (40.843, 4.391, 1.7306),
        (-446.649, d10, None),  # 10
        (0.0, 0.618, None),
        (35.173, 3.468, 1.5379),
        (-25.518, 1.835, 1.5736),
        (-51.491, d14, None),
        (387.75, 1.726, 1.785),  # 15
        (23.589, 5.266, None),
        (-13.857, 1.846, 1.7526),
        (59.027, 7.288, 1.5802),
        (-18.948, 0.17, None),
        (196.349, 5.027, 1.7443),  # 20
        (-41.835, d21, None),
        (41.332, 5.263, 1.7427),
        (-470.461, 4.188, None),
        (0.0, 23.0, 1.5168),
        (0.0, 4.0, None),  # 25
        (0.0, 0.5, 1.523014),
        (0.0, 1.0, None),
        (0.0, 2.2, 1.5168),
        (0.0, d29, None),  # 29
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
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
print(json.dumps(out))
