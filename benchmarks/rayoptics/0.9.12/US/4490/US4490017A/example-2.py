"""Zoom lens, 14 elements, 12.9 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.64  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (139.993, 2.0, 1.80518),  # 1
    (52.2, 7.98, 1.62041),
    (-296.968, 0.1, None),
    (47.4, 5.34, 1.713),
    (169.296, 1.97, None),  # 5
    (297.3, 1.2, 1.67),
    (16.9, 4.5, None),
    (-52.445, 1.2, 1.7725),
    (25.815, 1.63, None),
    (27.625, 3.12, 1.84666),  # 10
    (1141.732, 31.75, None),
    (-30.186, 1.2, 1.618),
    (-199.745, 9.02, None),
    (84.817, 4.59, 1.6968),
    (-49.138, 0.1, None),  # 15
    (44.0, 3.3, 1.713),
    (-800.0, 0.1, None),
    (24.75, 2.83, 1.7725),
    (54.61, 3.14, None),
    (-68.0, 1.2, 1.84666),  # 20
    (56.177, 0.9, None),
    (23.205, 7.32, 1.58913),
    (-174.75, 0.14, None),
    (20.698, 1.5, 1.84666),
    (10.71, 9.66, None),  # 25
    (19.31, 2.88, 1.66892),
    (260.0, 13.57642, None),  # 27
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
