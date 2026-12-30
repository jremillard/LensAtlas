"""Camera lens, 11 elements, 200 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (380.0, 10.5, 1.62041),  # 1
    (-638.0, 0.3, None),
    (115.0, 15.5, 1.50032),
    (-939.0, 1.8, None),
    (-498.693, 5.0, 1.75692),  # 5
    (230.784, 1.0, None),
    (175.0, 11.0, 1.50032),
    (5631.099, 36.739, None),
    (-384.0, 7.5, 1.79504),
    (-127.0, 2.6, 1.4645),  # 10
    (269.0, 21.4, None),
    (-164.945, 3.4, 1.4645),
    (69.014, 21.791, None),
    (170.0, 6.5, 1.6935),
    (-131.7, 2.0, None),  # 15
    (-205.621, 2.0, 1.59507),
    (64.2, 11.0, 1.6968),
    (-194.1, 22.0, None),
    (-127.991, 3.0, 1.4645),
    (-258.054, 64.060136, None),  # 20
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
