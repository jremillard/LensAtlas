"""Projection lens, 9 elements, 59.197 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 859.8495  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (107.033, 3.0, 1.59143),  # 1
    (55.32, 11.0, None),
    (234.256, 8.5, 1.62408),
    (-215.585, 0.2, None),
    (114.654, 3.0, 1.66152),  # 5
    (42.615, 46.18, None),
    (-281.756, 2.0, 1.6966),
    (28.047, 7.5, 1.62408),
    (-681.778, 64.17, None),
    (-211.007, 2.0, 1.79192),  # 10
    (135.251, 7.6, 1.51825),
    (-105.699, 0.3, None),
    (-381.373, 6.7, 1.51825),
    (-88.427, 0.2, None),
    (238.375, 8.5, 1.51825),  # 15
    (-99.555, 170.7131, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
