"""Camera lens, 9 elements, 100 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (51.854, 7.129, 1.51633),  # 1
    (0.0, 0.1, None),
    (35.791, 15.362, 1.51633),
    (41.845, 3.648, None),
    (-294.05, 1.5, 1.6727),  # 5
    (24.728, 1.969, None),
    (29.724, 1.489, 1.51633),
    (13.733, 0.937, None),
    (13.877, 5.677, 1.51633),
    (0.0, 1.0, None),  # 10
    (0.0, 1.75, 1.60311),
    (8.0, 5.5, 1.58913),
    (33.211, 3.371, None),
    (61.089, 2.837, 1.7725),
    (-27.635, 1.0, 1.54072),  # 15
    (-240.19, 59.817725, None),  # 16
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
