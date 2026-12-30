"""Camera lens, 7 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (53.093, 5.8053, 1.816),  # 1
    (59.9196, 0.3333, None),
    (29.5248, 8.3333, 1.816),
    (49.9079, 4.3333, None),
    (139.2884, 2.9026, 1.76182),  # 5
    (23.8537, 2.5543, None),
    (37.4819, 7.808, 1.72),
    (-80.2117, 2.9157, 1.51633),
    (97.2536, 2.3221, None),
    (0.0, 13.9245, None),  # 10
    (327.45, 8.7942, 1.7725),
    (-293.7912, 5.8477, None),
    (-66.4262, 7.3688, 1.5927),
    (-87.7115, 36.94379, None),  # 14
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
