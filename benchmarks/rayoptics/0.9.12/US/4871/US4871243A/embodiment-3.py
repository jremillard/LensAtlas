"""Camera lens, 10 elements, 51 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (267.298, 3.0, 1.6968),  # 1
    (-97.829, 0.15, None),
    (23.889, 2.6, 1.8061),
    (63.962, 0.7, None),
    (476.071, 3.45, 1.70154),  # 5
    (18.344, 0.72, None),
    (26.132, 2.9, 1.72),
    (28.25, 3.5, None),
    (0.0, 5.27, None),
    (-14.22, 1.47, 1.80518),  # 10
    (-1460.734, 3.6, 1.834),
    (-18.988, 0.15, None),
    (471.796, 3.18, 1.804),
    (-34.315, 0.8, None),
    (52.985, 1.63, 1.7859),  # 15
    (243.3, 1.15, 1.65844),
    (33.32, 2.5, None),
    (112.9, 1.44, 1.51633),
    (396.556, 38.42217, None),  # 19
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
