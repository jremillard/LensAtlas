"""Reproduction lens, 7 elements, 100 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (82.245, 11.66, 1.6935),  # 1
    (363.69, 0.13, None),
    (47.293, 17.35, 1.6935),
    (471.86, 7.17, 1.62588),
    (26.845, 31.7, None),  # 5
    (-29.04, 9.47, 1.69895),
    (395.26, 11.79, 1.6935),
    (-50.5, 0.2, None),
    (-323.18, 6.74, 1.6935),
    (-64.04, 0.17, None),  # 10
    (194.09, 5.71, 1.6935),
    (-198.2, 26.35, None),
    (0.0, 38.67, 1.51633),
    (0.0, 11.851, None),  # 14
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
