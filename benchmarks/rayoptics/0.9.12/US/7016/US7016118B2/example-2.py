"""Zoom projection lens, 37.0 to 47.9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d14, d16, d21
    1: (14.71, 15.27, 1.31, 10.34, 0.5),
    2: (1.46, 15.87, 2.87, 13.21, 8.73),
}


def rows(d6, d12, d14, d16, d21):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (109.21, 2.1, 1.615),  # 1
        (31.189, 8.92, None),
        (-91.293, 1.9, 1.489),
        (90.529, 0.71, None),
        (63.301, 3.35, 1.839),  # 5
        (179.144, d6, None),
        (167.261, 5.25, 1.839),
        (-89.855, 0.15, None),
        (58.151, 4.41, 1.839),
        (569.021, 1.18, None),  # 10
        (-174.04, 1.65, 1.854),
        (636.179, d12, None),
        (35.715, 4.75, 1.699),
        (-112.024, d14, None),
        (903.306, 1.15, 1.768),  # 15
        (22.234, d16, None),
        (-16.99, 1.5, 1.812),
        (103.311, 8.91, 1.661),
        (-25.64, 0.15, None),
        (-325.58, 5.49, 1.661),  # 20
        (-41.802, d21, None),
        (82.451, 6.37, 1.768),
        (-103.161, 4.8, None),
        (0.0, 30.0, 1.518),
        (0.0, 0.0, None),  # 25
        (0.0, 0.7, 1.763),
        (0.0, 0.0, None),
        (0.0, 0.4, 1.502),
        (0.0, 0.0, None),
        (0.0, 2.3, 1.492),  # 30
        (0.0, 7.8745, None),  # 31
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
print(json.dumps(out))
