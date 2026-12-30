"""Zoom lens, 11 elements, 15.06 to 43.63 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.75  # no value depends on it

POSITIONS = {  # d5, d10, d12, d20
    1: (1.8375, 18.6068, 8.8983, 13.64),
    2: (12.4237, 12.1419, 4.777, 13.64),
    3: (18.6442, 1.1399, 9.5584, 13.64),
}


def rows(d5, d10, d12, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (126.5, 1.0, 1.5914),  # 1
        (28.37, 10.5, 1.4911),
        (-121.659, 0.1, None),
        (30.654, 6.3, 1.4911),
        (473.205, d5, None),  # 5
        (-627.475, 1.0, 1.4911),
        (11.685, 4.0, None),
        (-24.512, 1.0, 1.4911),
        (11.559, 3.5, 1.5914),
        (85.329, d10, None),  # 10
        (51.959, 2.2, 1.4911),
        (-44.546, d12, None),
        (10.854, 5.2, 1.4978),
        (-139.132, 2.13, None),
        (-21.792, 4.8, 1.5914),  # 15
        (9.605, 2.45, None),
        (34.579, 4.3, 1.4911),
        (-29.492, 0.2, None),
        (14.981, 6.0, 1.4911),
        (-32.857, d20, None),  # 20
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
