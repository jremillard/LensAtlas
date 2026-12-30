"""Reproduction lens, 6 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 0.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3173, 1.52287),  # 1
    (0.0, 8.7347, None),
    (2.4516, 0.1695, 1.51633),
    (0.8349, 0.4442, None),
    (0.7325, 0.253, 1.72),  # 5
    (-3.7637, 0.1461, None),
    (-0.4965, 0.0534, 1.74077),
    (1.6977, 0.0284, None),
    (-3.1462, 0.1536, 1.755),
    (-0.5251, 0.0326, None),  # 10
    (4.7802, 0.1144, 1.755),
    (-1.5031, 0.0776, None),
    (1.9016, 0.0868, 1.53172),
    (1.2542, 0.8849, None),
    (0.0, 0.0668, 1.51633),  # 15
    (0.0, 0.0, None),  # 16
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)]))
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
print(json.dumps(out))
