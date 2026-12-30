"""Camera lens, 8 elements, 13.1 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.65  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (56.01, 3.5, 1.80518),  # 1
    (-6382.79, 0.15, None),
    (28.83, 1.9, 1.6968),
    (11.09, 25.34, None),
    (-25.17, 1.9, 1.53172),  # 5
    (20.81, 3.5, 1.804),
    (67.17, 7.2, None),
    (0.0, 1.2, None),
    (-477.86, 3.8, 1.6968),
    (-26.74, 0.15, None),  # 10
    (44.04, 6.0, 1.60311),
    (-19.06, 2.5, 1.84666),
    (-62.8, 0.15, None),
    (30.31, 3.6, 1.713),
    (588.56, 14.0, None),  # 15
    (0.0, 5.4, 1.51633),
    (0.0, 6.123468, None),  # 17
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
