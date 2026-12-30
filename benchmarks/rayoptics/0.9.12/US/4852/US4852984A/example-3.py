"""Camera lens, 11 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (90.01, 8.7, 1.60311),  # 1
    (2578.31, 0.16, None),
    (60.23, 8.8, 1.6968),
    (152.46, 0.16, None),
    (40.7, 9.78, 1.72),  # 5
    (92.95, 1.09, None),
    (120.41, 1.63, 1.76182),
    (28.59, 9.24, None),
    (102.31, 1.63, 1.6228),
    (39.61, 6.52, None),  # 10
    (-97.19, 1.63, 1.62374),
    (108.69, 5.43, 1.7552),
    (-445.2, 18.59, None),
    (-36.34, 2.17, 1.72825),
    (-326.06, 6.52, 1.7725),  # 15
    (-51.63, 0.22, None),
    (-145.51, 4.54, 1.7859),
    (-60.93, 0.22, None),
    (63.21, 6.07, 1.6968),
    (2004.59, 42.221843, None),  # 20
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
