"""Projection lens, 13 elements, 15.93 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (26.011, 1.2, 1.84666),  # 1
    (14.637, 5.49, None),
    (3007.364, 3.38, 1.8061),
    (-43.854, 0.2, None),
    (-187.654, 1.2, 1.72916),  # 5
    (17.732, 2.24, None),
    (82.098, 1.2, 1.84666),
    (26.749, 7.56, None),
    (-1883.359, 3.27, 1.62004),
    (-38.248, 5.78, None),  # 10
    (-16.753, 3.39, 1.497),
    (-15.513, 1.06, None),
    (59.742, 4.42, 1.72825),
    (-79.227, 20.38, None),
    (-31.526, 1.2, 1.8042),  # 15
    (19.091, 5.02, 1.497),
    (-30.096, 7.32, None),
    (47.623, 5.98, 1.497),
    (-25.64, 0.2, None),
    (39.941, 1.2, 1.8061),  # 20
    (16.111, 6.97, 1.48749),
    (-157.027, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (0.0, 3.0, 1.48745),  # 25
    (0.0, 0.643467, None),  # 26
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
