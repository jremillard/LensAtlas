"""Zoom lens, 14 elements, 100 to 300 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d16, d24
    1: (1.2867, 37.0072, 19.4382, 85.695727),
    2: (28.9894, 20.51, 27.6651, 85.06743),
    3: (56.6921, 4.0128, 2.2583, 118.067571),
}


def rows(d5, d11, d16, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (79.795, 3.0, 1.80518),  # 1
        (58.259, 6.0, 1.48749),
        (119.806, 0.2, None),
        (76.784, 5.5, 1.48749),
        (-950.411, d5, None),  # 5
        (-87.416, 2.4, 1.84666),
        (-48.398, 1.0, 1.6968),
        (93.925, 2.93, None),
        (-74.52, 2.1, 1.80518),
        (-37.764, 1.0, 1.7725),  # 10
        (1739.31, d11, None),
        (823.111, 5.3, 1.497),
        (-29.04, 2.4, 1.84666),
        (-40.282, 0.1, None),
        (87.761, 3.3, 1.48749),  # 15
        (-141.455, d16, None),
        (-39.52, 2.5, 1.61405),
        (-193.451, 15.21, None),
        (-407.647, 4.0, 1.7725),
        (-49.67, 25.6, None),  # 20
        (-31.864, 2.0, 1.7725),
        (-36.503, 0.1, None),
        (227.519, 4.0, 1.63636),
        (73.558, d24, None),  # 24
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
