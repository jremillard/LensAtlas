"""Zoom lens, 12 elements, 15.063 to 43.635 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.75  # no value depends on it

POSITIONS = {  # d5, d11, d13, d23
    1: (1.78, 19.596, 4.69, 12.29),
    2: (12.346, 13.143, 0.577, 12.29),
    3: (18.555, 2.161, 5.35, 12.29),
}


def rows(d5, d11, d13, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (154.994, 1.0, 1.5914),  # 1
        (30.139, 11.0, 1.4988),
        (-102.25, 0.1, None),
        (29.529, 6.0, 1.4911),
        (185.427, d5, None),  # 5
        (107.699, 1.0, 1.4988),
        (13.985, 4.0, None),
        (-25.888, 1.0, 1.4988),
        (12.398, 0.5, None),
        (13.384, 3.0, 1.7552),  # 10
        (27.822, d11, None),
        (75.831, 2.2, 1.4911),
        (-35.034, d13, None),
        (0.0, 7.5, 1.575),
        (0.0, 5.9, None),  # 15
        (10.882, 5.2, 1.5186),
        (-66.021, 2.13, None),
        (-19.171, 4.8, 1.5914),
        (9.355, 2.45, None),
        (38.769, 4.3, 1.4988),  # 20
        (-29.73, 0.2, None),
        (14.651, 6.0, 1.4988),
        (-32.052, d23, None),  # 23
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["bf_3"] = focus(lens)
print(json.dumps(out))
