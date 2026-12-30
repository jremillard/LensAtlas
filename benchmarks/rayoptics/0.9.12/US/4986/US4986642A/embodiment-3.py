"""Endoscope objective, 5 elements, 1 mm, f/4.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.049  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1944, 1.883),  # 1
    (0.6964, 0.6552, None),
    (0.0, 0.486, 1.53172),
    (0.0, 0.319, None),
    (-10.1955, 0.8448, 1.68893),  # 5
    (-1.1752, 0.4423, 1.51633),
    (-1.6858, 0.2914, None),
    (9.7282, 1.2258, 1.618),
    (-1.022, 0.1065, 1.84666),
    (-2.0389, 0.2078, None),  # 10
    (0.0, 0.1215, 1.51633),
    (0.0, 4.4957, 1.8061),
    (0.0, 0.5537702, None),  # 13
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)]))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)]))
print(json.dumps(out))
