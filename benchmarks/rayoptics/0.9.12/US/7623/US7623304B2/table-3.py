"""Projection lens, 12 elements, 15.93 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (30.26, 1.2, 1.834),  # 1
    (14.55, 5.34, None),
    (746.768, 3.69, 1.51742),
    (-36.892, 0.2, None),
    (556.942, 1.2, 1.8042),  # 5
    (19.974, 2.25, None),
    (75.049, 1.2, 1.8042),
    (28.881, 6.41, None),
    (107.803, 4.4, 1.54072),
    (-33.114, 2.42, None),  # 10
    (-18.186, 3.42, 1.48749),
    (-15.806, 10.32, None),
    (46.393, 3.0, 1.80518),
    (486.433, 15.5, None),
    (-44.724, 2.29, 1.834),  # 15
    (31.561, 0.62, None),
    (50.917, 3.95, 1.48749),
    (-30.001, 7.74, None),
    (38.277, 5.71, 1.48749),
    (-32.416, 0.2, None),  # 20
    (39.538, 1.2, 1.8061),
    (16.175, 6.72, 1.48749),
    (-197.49, 34.63, None),
    (0.0, 3.0, 1.48745),
    (0.0, 0.6375022, None),  # 25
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
