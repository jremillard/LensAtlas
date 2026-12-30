"""Zoom lens, 15 elements, 12.9 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.64  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (139.993, 2.0, 1.80518),  # 1
    (52.754, 7.5, 1.62041),
    (-312.4, 0.1, None),
    (47.092, 5.73, 1.713),
    (163.954, 1.96, None),  # 5
    (320.0, 1.2, 1.6968),
    (17.239, 4.48, None),
    (-52.2, 1.2, 1.734),
    (25.2, 1.82, None),
    (27.5, 2.8, 1.84666),  # 10
    (270.359, 32.92, None),
    (-30.207, 1.2, 1.48749),
    (-1381.595, 8.09, None),
    (85.349, 4.19, 1.62041),
    (-43.45, 0.1, None),  # 15
    (44.03, 3.59, 1.734),
    (-684.351, 0.1, None),
    (24.854, 2.8, 1.7725),
    (60.0, 3.31, None),
    (-65.5, 1.2, 1.84666),  # 20
    (41.418, 2.54, None),
    (23.27, 5.18, 1.55963),
    (-96.56, 1.3, None),
    (20.983, 1.5, 1.84666),
    (11.525, 6.19, None),  # 25
    (472.0, 1.49, 1.68893),
    (-106.3, 1.25, None),
    (19.696, 2.18, 1.58144),
    (74.2, 14.670466, None),  # 29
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
