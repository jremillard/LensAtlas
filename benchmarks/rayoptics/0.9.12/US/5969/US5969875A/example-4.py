"""Projection lens, 11 elements, 25.09 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (72.79, 15.99, 1.51633),  # 1
    (-3217.3, 0.2, None),
    (43.77, 3.2, 1.60311),
    (26.2, 15.73, None),
    (-83.17, 2.5, 1.60311),  # 5
    (30.55, 8.46, None),
    (769.54, 4.96, 1.51633),
    (-76.21, 8.46, None),
    (-63.48, 2.0, 1.60311),
    (30.55, 8.25, None),  # 10
    (192.19, 7.38, 1.84666),
    (-56.72, 20.05, None),
    (-38.4, 9.21, 1.51633),
    (-30.39, 0.18, None),
    (-169.63, 2.5, 1.84666),  # 15
    (49.37, 12.03, 1.60311),
    (-68.72, 0.2, None),
    (98.74, 7.54, 1.60311),
    (-98.74, 15.0, None),
    (0.0, 58.93, None),  # 20
    (32.28, 8.0, 1.51633),
    (0.0, 10.034644, None),  # 22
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
