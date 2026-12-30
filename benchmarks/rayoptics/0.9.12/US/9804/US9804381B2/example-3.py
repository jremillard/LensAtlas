"""Oblique-viewing endoscope objective, 4 elements, 0.6225 mm, f/5.802. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.031  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2907, 1.88815),  # 1
    (0.6741, 0.2904, None),
    (0.0, 2.2774, 1.88815),
    (0.0, 0.1453, None),
    (0.0, 0.1316, None),  # 5
    (2.327, 0.5463, 1.79012),
    (-2.0048, 0.1708, None),
    (2.3145, 0.7102, 1.51825),
    (-0.8563, 0.2907, 1.93429),
    (-2.384, 0.187, None),  # 10
    (0.0, 0.5814, 1.523),
    (0.0, 0.4016, None),
    (0.0, 0.3198, 1.51825),
    (0.0, 0.0097, 1.515),
    (0.0, 0.3876, 1.507),  # 15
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
