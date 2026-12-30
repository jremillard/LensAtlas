"""Endoscope objective, 10 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it
DISTANCE = 0.001435  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 1.385, 1.51633),  # 1
    (0.0, 1.7313, None),
    (-3.7978, 0.7756, 1.755),
    (-2.5512, 0.1662, None),
    (7.9003, 1.662, 1.497),  # 5
    (-4.9723, 0.4571, None),
    (6.8767, 1.662, 1.43389),
    (-3.4598, 0.6925, 1.64769),
    (-6.7756, 0.4155, None),
    (3.9211, 1.2742, 1.497),  # 10
    (-5.464, 0.554, 1.74077),
    (10.0734, 1.2881, None),
    (-4.0748, 0.4155, 1.71736),
    (1.8283, 0.831, 1.497),
    (7.9155, 0.1385, None),  # 15
    (2.1662, 1.3158, 1.7618),
    (-1.795, 0.8033, 1.6935),
    (1.2922, 25.8664, None),  # 18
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
print(json.dumps(out))
