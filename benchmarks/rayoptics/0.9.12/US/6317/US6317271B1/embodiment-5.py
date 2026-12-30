"""Zoom lens, 13 elements, 44.3 to 84.5 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19, d25
    1: (41.711, 3.328, 9.832, 40.177053),
    2: (15.672, 7.854, 5.307, 47.100841),
    3: (1.2, 11.86, 1.3, 55.687971),
}


def rows(d6, d13, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (152.134, 1.5, 1.72916),  # 1
        (43.956, 7.368, None),
        (-205.247, 1.5, 1.618),
        (87.05, 0.2, None),
        (62.085, 4.716, 1.80518),  # 5
        (188.288, d6, None),
        (75.309, 6.747, 1.618),
        (-93.631, 0.15, None),
        (44.055, 9.669, 1.48749),
        (-64.97, 1.5, 1.80518),  # 10
        (111.79, 5.098, None),
        (55.165, 6.0, 1.804),
        (154.812, d13, None),
        (0.0, 2.586, None),
        (-80.675, 4.0, 1.80518),  # 15
        (-35.953, 1.3, 1.48749),
        (35.953, 4.111, None),
        (-49.865, 1.3, 1.48749),
        (1734.924, d19, None),
        (149.026, 3.802, 1.72916),  # 20
        (-51.575, 0.15, None),
        (95.263, 4.957, 1.72916),
        (-50.939, 0.797, None),
        (-37.612, 1.5, 1.76182),
        (-1151.998, d25, None),  # 25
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
