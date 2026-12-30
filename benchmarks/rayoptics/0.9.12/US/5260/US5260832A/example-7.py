"""Lithography lens for 248 nm, NA 0.48, example 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 26  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1439.092, 13.876, 1.50838),  # 1
    (-960.36, 0.125, None),
    (666.083, 12.5, 1.50838),
    (182.084, 14.112, None),
    (1896.2, 12.5, 1.50838),  # 5
    (212.178, 66.696, None),
    (383.213, 26.225, 1.50838),
    (-405.603, 0.125, None),
    (278.896, 25.759, 1.50838),
    (-671.954, 0.125, None),  # 10
    (212.136, 33.976, 1.50838),
    (-543.385, 0.125, None),
    (2010.73, 12.5, 1.50838),
    (84.549, 33.039, None),
    (-124.255, 12.5, 1.50838),  # 15
    (152.113, 19.745, None),
    (1275.45, 13.05, 1.50838),
    (-627.003, 15.823, None),
    (732.677, 17.262, 1.50838),
    (-393.765, 0.125, None),  # 20
    (449.22, 26.819, 1.50838),
    (-178.779, 53.499, None),
    (365.033, 12.5, 1.50838),
    (118.635, 25.3, None),
    (-99.983, 38.782, 1.50838),  # 25
    (1359.503, 37.528, None),
    (-922.878, 40.11, 1.50838),
    (-201.836, 0.125, None),
    (1275.499, 29.638, 1.50838),
    (-257.024, 0.125, None),  # 30
    (326.989, 30.482, 1.50838),
    (-661.938, 0.125, None),
    (177.265, 26.48, 1.50838),
    (500.907, 0.125, None),
    (121.991, 61.152, 1.50838),  # 35
    (70.628, 26.894, None),
    (-1299.508, 12.5, 1.50838),
    (2084.322, 0.125, None),
    (60.854, 14.152, 1.50838),
    (62.437, 11.022, None),  # 40
    (134.373, 27.397, 1.50838),
    (133.048, 0.125, None),
    (68.073, 16.337, 1.50838),
    (356.069, 3.427, None),
    (-286.67, 10.0, 1.50838),  # 45
    (7501.444, 15.046, None),  # 46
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
