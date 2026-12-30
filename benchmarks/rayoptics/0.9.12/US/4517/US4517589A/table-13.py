"""Reproduction lens, 7 elements, 100 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (82.385, 12.58, 1.6935),  # 1
    (372.67, 0.13, None),
    (46.668, 18.25, 1.6935),
    (395.72, 7.08, 1.62588),
    (25.784, 31.6, None),  # 5
    (-29.351, 9.3, 1.69895),
    (170.67, 12.6, 1.6935),
    (-49.351, 0.2, None),
    (-488.46, 7.38, 1.6935),
    (-71.185, 0.17, None),  # 10
    (209.871, 10.0, 1.6935),
    (-160.0, 26.35, None),
    (0.0, 38.67, 1.51633),
    (0.0, 7.99253, None),  # 14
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
