"""Camera lens with exchangeable component, 9 elements, 58.5 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (31.046, 1.3, 1.80518),  # 1
    (19.417, 2.886, 1.60311),
    (32.107, 0.15, None),
    (15.894, 4.313, 1.6968),
    (47.193, 11.661, None),  # 5
    (-29.531, 2.0, 1.54869),
    (-9.021, 0.8, 1.6968),
    (41.549, 2.2, None),
    (45.049, 1.3, 1.5927),
    (20.708, 2.993, 1.7725),  # 10
    (-38.312, 6.398, None),
    (-10.567, 1.7, 1.59551),
    (-13.554, 0.15, None),
    (62.783, 3.0, 1.6968),
    (66.311, 18.34138, None),  # 15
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
