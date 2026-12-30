"""Wide-angle lens, 6 elements, 1.49 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.074  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (44.642857, 0.9, 1.729),  # 1
    (3.475605, 2.665, None),
    (57.741676, 0.8, 1.804),
    (4.872857, 0.686, None),
    (16.295967, 4.5, 1.847),  # 5
    (-16.295967, 5.587, None),
    (15.396205, 1.212, 1.619),
    (-8.830435, -0.064, None),
    (0.0, 0.247, None),
    (5.586419, 3.04, 1.729),  # 10
    (-3.08642, 0.01, None),
    (-3.08642, 2.105, 1.847),
    (-28.881458, 0.5, None),
    (0.0, 0.15, 1.517),
    (0.0, 0.5, None),  # 15
    (0.0, 0.3, 1.517),
    (0.0, 1.358, None),  # 17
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
