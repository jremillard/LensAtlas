"""Objective for an image intensifier tube, with barrel distortion, 10 elements, 100 mm, f/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (164.764, 11.5, 1.784272),  # 1
    (426.423, 0.5, None),
    (124.141, 22.44, 1.788309),
    (-238.359, 5.88, 1.698951),
    (215.33, 16.648, None),  # 5
    (-173.697, 6.255, 1.647689),
    (84.938, 11.559, None),
    (135.873, 13.183, 1.6968),
    (-413.673, 14.164, None),
    (104.714, 28.61, 1.6968),  # 10
    (-180.357, 5.004, 1.584064),
    (-582.824, 0.5, None),
    (195.284, 32.537, 1.6968),
    (-70.124, 5.004, 1.698951),
    (-391.939, 17.069, None),  # 15
    (-77.91, 4.003, 1.917613),
    (667.205, 3.729, None),  # 17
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
