"""Zoom lens, 12 elements, 71.5 to 204.999 mm, f/4.1 to 5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (2.25, 19.898, 41.337),
    2: (22.806, 8.849, 53.103),
    3: (29.375, 0.957, 69.563),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (98.438, 3.5, 1.4645),  # 1
        (802.616, 0.1, None),
        (76.116, 2.0, 1.80458),
        (44.695, 7.3, 1.51835),
        (-279.389, d5, None),  # 5
        (-128.684, 1.2, 1.6516),
        (20.994, 3.2, 1.86074),
        (37.184, 4.1, None),
        (-37.845, 1.2, 1.6516),
        (6107.025, d10, None),  # 10
        (119.16, 4.3, 1.50137),
        (-37.088, 0.2, None),
        (71.445, 5.3, 1.5186),
        (-29.228, 1.4, 1.7552),
        (-333.136, 0.8, None),  # 15
        (22.903, 3.6, 1.54814),
        (38.213, 34.8, None),
        (-15.897, 2.1, 1.77279),
        (-24.699, 0.2, None),
        (-306.837, 2.8, 1.86074),  # 20
        (-82.419, d21, None),  # 21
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
