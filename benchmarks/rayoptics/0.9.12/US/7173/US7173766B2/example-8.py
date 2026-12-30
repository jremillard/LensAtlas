"""Projection zoom lens, 24 to 31 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d10, d16, d25, d30
    1: (3.8331, 11.0122, 2.2131, 1.27, 12.949),
    2: (2.939, 0.4289, 8.831, 3.0896, 13.375),
}


def rows(d8, d10, d16, d25, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (54.634, 6.5, 1.8042),  # 1
        (179.057, 0.2, None),
        (36.987, 1.6, 1.7725),
        (22.631, 7.7, None),
        (204.301, 1.5, 1.60311),  # 5
        (24.083, 10.0, None),
        (-39.931, 1.4, 1.497),
        (65.204, d8, None),
        (304.48, 5.0, 1.8042),
        (-70.059, d10, None),  # 10
        (41.848, 8.4, 1.62004),
        (-34.535, 1.0, 1.78472),
        (-73.405, 18.4, None),
        (61.881, 5.0, 1.497),
        (-26.154, 1.0, 1.64),  # 15
        (-42.908, d16, None),
        (-136.915, 2.0, 1.71736),
        (46.267, 5.6, None),
        (-18.475, 1.0, 1.7552),
        (67.041, 8.1, 1.60311),  # 20
        (-26.352, 0.2, None),
        (-229.169, 5.4, 1.7725),
        (-49.786, 0.2, None),
        (65.567, 4.4, 1.60311),
        (0.0, d25, None),  # 25
        (50.265, 5.5, 1.78472),
        (252.444, 0.8, None),
        (0.0, 25.0, 1.58913),
        (0.0, 3.0, 1.5168),
        (0.0, d30, None),  # 30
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
print(json.dumps(out))
