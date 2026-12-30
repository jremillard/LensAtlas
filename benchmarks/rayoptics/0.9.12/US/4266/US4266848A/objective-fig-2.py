"""Night vision objective, 8 elements, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (93.72, 19.67, 1.7918),  # 1
    (406.77, 0.44, None),
    (61.08, 25.35, 1.8017),
    (-202.4, 3.06, 1.9276),
    (38.54, 18.14, None),  # 5
    (0.0, 6.56, None),
    (-63.32, 4.37, 1.9276),
    (205.34, 13.33, 1.7923),
    (-197.37, 0.44, None),
    (378.53, 18.58, 1.7923),  # 10
    (-81.16, 0.44, None),
    (75.53, 17.48, 1.7162),
    (174.02, 21.94, None),
    (66.59, 21.86, 1.9276),
    (64.7, 16.82, None),  # 15
    (0.0, 0.0, None),  # 16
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
