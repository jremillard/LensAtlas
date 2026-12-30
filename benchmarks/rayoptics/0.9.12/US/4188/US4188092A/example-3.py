"""Camera lens, 11 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.5255, 0.1385, 1.60311),  # 1
    (12.069, 0.0081, None),
    (1.734, 0.0611, 1.64769),
    (0.5646, 0.2034, None),
    (1.7074, 0.0977, 1.51742),  # 5
    (5.5931, 0.0774, None),
    (3.6731, 0.0407, 1.60311),
    (0.6413, 0.1589, None),
    (1.416, 0.1222, 1.80518),
    (-4.4086, 0.5701, 1.60311),  # 10
    (5.0857, 0.0815, None),
    (2.828, 0.1711, 1.804),
    (-1.0858, 0.1173, None),
    (-1.1667, 0.0391, 1.80518),
    (1.8444, 0.054, None),  # 15
    (-5.5811, 0.0407, 1.80518),
    (4.0765, 0.1581, 1.6968),
    (-0.9331, 0.0061, None),
    (6.3838, 0.11, 1.7725),
    (-2.3104, 1.497579, None),  # 20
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
