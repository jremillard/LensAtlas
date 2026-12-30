"""Endoscope objective, 6 elements, 1 mm, f/3.016. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (5.3227, 0.3327, 1.883),  # 1
    (0.7651, 0.4657, None),
    (0.0, 0.3327, 1.53172),
    (0.0, 0.5089, None),
    (2.3472, 0.3279, 1.741),  # 5
    (-8.0069, 0.2324, None),
    (8.0069, 0.3279, 1.741),
    (-2.3472, 0.0665, None),
    (0.0, 0.0665, None),
    (4.0786, 0.5611, 1.51633),  # 10
    (-0.7418, 0.3327, 1.80518),
    (-1.2948, 0.4657, None),
    (-0.9542, 0.3327, 1.72825),
    (-1.8356, 0.6653, None),
    (0.0, 0.3327, 1.51633),  # 15
    (0.0, -0.07589325, None),  # 16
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
