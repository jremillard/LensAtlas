"""Camera lens, 8 elements, 13.3 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.66  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (57.67, 3.7, 1.80518),  # 1
    (-270.27, 0.15, None),
    (41.09, 1.9, 1.804),
    (14.44, 15.7, None),
    (-12.51, 3.35, 1.51633),  # 5
    (-27.97, 16.77, None),
    (0.0, 2.7, None),
    (251.74, 4.4, 1.7725),
    (-50.31, 0.15, None),
    (20.45, 4.3, 1.60311),  # 10
    (137.06, 1.7, 1.84666),
    (18.96, 3.6, None),
    (83.01, 3.5, 1.60311),
    (-46.63, 0.15, None),
    (20.95, 3.7, 1.60311),  # 15
    (215.29, 14.0, None),
    (0.0, 5.4, 1.51633),
    (0.0, 7.038539, None),  # 18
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
