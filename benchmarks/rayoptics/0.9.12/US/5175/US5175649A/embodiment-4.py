"""Zoom lens, 6 elements, 10 to 20 mm, f/4 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.5  # no value depends on it

POSITIONS = {  # d4, d12, d14
    1: (16.492, 4.894, 1.16613),
    2: (7.639, 7.71, 1.145939),
    3: (1.0, 11.932, 1.094429),
}


def rows(d4, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (4331.5204, 1.0, 1.7725),  # 1
        (9.6465, 3.0243, None),
        (12.1915, 1.9, 1.80518),
        (20.0784, d4, None),
        (0.0, 0.2, None),  # 5
        (23.7852, 1.9, 1.757),
        (-21.9595, 0.2, None),
        (7.9079, 3.4046, 1.57309),
        (-15.6754, 3.6339, 1.80518),
        (5.7775, 5.6536, None),  # 10
        (19.7842, 1.9, 1.7725),
        (-41.9424, d12, None),
        (0.0, 0.6, 1.51633),
        (0.0, d14, None),  # 14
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
