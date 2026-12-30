"""Telephoto lens, 14 elements, 299.99 mm, f/2.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (149.921, 17.0, 1.497),  # 1
    (-287.346, 0.15, None),
    (107.686, 12.0, 1.43387),
    (948.608, 4.36, None),
    (-337.599, 4.5, 1.7725),  # 5
    (151.227, 14.92, None),
    (82.152, 15.0, 1.497),
    (9334.428, 0.15, None),
    (52.124, 5.0, 1.58144),
    (43.474, 34.0, None),  # 10
    (214.749, 3.99, 1.84666),
    (-590.486, 0.58, None),
    (-509.687, 2.2, 1.883),
    (70.924, 22.54, None),
    (0.0, 7.64, None),  # 15
    (139.913, 1.8, 1.84666),
    (40.306, 8.7, 1.816),
    (-250.105, 1.0, None),
    (63.188, 5.0, 1.84666),
    (-180.442, 1.7, 1.755),  # 20
    (35.743, 5.52, None),
    (-93.126, 1.65, 1.83481),
    (83.876, 2.5, None),
    (106.897, 4.7, 1.72916),
    (-211.862, 2.64, None),  # 25
    (54.058, 6.0, 1.48749),
    (259.048, 10.0, None),
    (0.0, 2.0, 1.51633),
    (0.0, 69.55, None),  # 29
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
