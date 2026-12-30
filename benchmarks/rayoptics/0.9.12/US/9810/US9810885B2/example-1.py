"""Camera lens, 7 elements, 5.35 mm, f/1.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.27  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (10.137, 2.0, 1.762),  # 1
    (32.8, 0.1, None),
    (5.9, 1.57, 1.72916),
    (2.133, 1.18, None),
    (10.35, 2.4, 1.72151),  # 5
    (25.0, 0.1, None),
    (0.0, 0.35, None),
    (-7.232, 0.7, 1.7552),
    (4.025, 1.694, 1.713),
    (-4.7, 0.28, None),  # 10
    (-12.552, 1.15, 1.7725),
    (-5.517, 0.1, None),
    (21.0, 1.22, 1.6779),
    (-18.0, 4.27, None),
    (0.0, 1.541, 1.51633),  # 15
    (0.0, 0.1, None),
    (0.0, 0.4, 1.51633),
    (0.0, 0.19229, None),  # 18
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
