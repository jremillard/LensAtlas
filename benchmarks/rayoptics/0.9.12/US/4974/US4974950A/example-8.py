"""Telephoto lens, 7 elements, 300 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (102.861, 2.9, 1.72916),  # 1
    (276.1, -0.1, None),
    (103.821, 5.19, 1.65844),
    (-181.826, -0.4, None),
    (-192.021, 3.93, 1.72047),  # 5
    (128.051, 72.86, None),
    (-200.0, 6.07, 1.53256),
    (-114.64, 8.36, None),
    (-291.075, 5.05, 1.755),
    (85.495, 15.92, None),  # 10
    (-30.811, 2.09, 1.58267),
    (-35.666, -0.0, None),
    (133.88, 2.97, 1.757),
    (-469.32, 136.21237, None),  # 14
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
