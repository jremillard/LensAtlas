"""Camera lens, 7 elements, 1 mm, f/1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (6.435, 0.23, 1.7725),  # 1
    (2.032, 0.47, None),
    (7.799, 0.67, 1.80517),
    (-5.342, 0.03, None),
    (1.413, 0.16, 1.7725),  # 5
    (0.85, 0.87, None),
    (0.0, 0.5, None),
    (-1.875, 0.86, 1.71299),
    (-1.598, 0.3, None),
    (0.0, 0.7, None),  # 10
    (-38.308, 0.2, 1.80517),
    (1.621, 0.9, 1.71299),
    (-3.191, 0.03, None),
    (2.248, 0.59, 1.7725),
    (51.783, 0.0, None),  # 15
    (0.0, 0.78, 1.51632),
    (0.0, 1.27, None),  # 17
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
