"""Zoom lens, 16 elements, 82.4 to 388.4 mm, f/4.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d18, d20, d25, d28
    1: (4.13, 20.88, 11.25, 50.33, 27.63, 41.009724),
    2: (45.96, 11.96, 20.17, 36.67, 17.32, 64.96358),
    3: (66.11, 2.1, 30.03, 40.91, 3.81, 74.231404),
}


def rows(d5, d12, d18, d20, d25, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (239.8352, 3.6, 1.79504),  # 1
        (115.2026, 9.5, 1.49782),
        (-252.5673, 0.2, None),
        (84.0283, 7.7, 1.49782),
        (371.7031, d5, None),  # 5
        (-266.4667, 1.8, 1.83481),
        (72.9431, 4.0, None),
        (-335.3573, 1.7, 1.72916),
        (37.6276, 5.0, 1.7847),
        (-314.5027, 5.2, None),  # 10
        (-64.3696, 2.0, 1.734),
        (302.4627, d12, None),
        (77.3663, 5.5, 1.60311),
        (-205.5291, 0.2, None),
        (174.276, 5.2, 1.49782),  # 15
        (-54.2264, 2.0, 1.80809),
        (-77.9537, 1.6, None),
        (0.0, d18, None),
        (-40.0175, 2.5, 1.48749),
        (-66.2219, d20, None),  # 20
        (161.3373, 2.9, 1.48749),
        (-94.9495, 0.2, None),
        (57.8327, 5.1, 1.48749),
        (-51.4556, 1.5, 1.80518),
        (-132.5543, d25, None),  # 25
        (-136.8248, 4.0, 1.80518),
        (-28.2489, 1.4, 1.795),
        (60.3266, d28, None),  # 28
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
