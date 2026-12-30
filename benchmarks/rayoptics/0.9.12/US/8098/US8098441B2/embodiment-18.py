"""Endoscope objective, 5 elements, 1 mm, f/7.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (6.2316, 0.2383, 1.88815),  # 1
    (0.7298, 0.4493, None),
    (5.8354, 1.0961, 1.93429),
    (0.0, 0.0204, None),
    (0.0, 1.7021, 1.83945),  # 5
    (-1.5523, 0.0681, None),
    (2.3645, 1.2936, 1.48915),
    (-1.4515, 0.2451, 1.93429),
    (-4.6058, 0.0681, None),
    (0.0, 0.2111, 1.51563),  # 10
    (0.0, 0.4582, None),
    (0.0, 0.2723, 1.52498),
    (0.0, 0.0204, None),
    (0.0, 0.6808, 1.51825),
    (0.0, 0.4425, 1.50792),  # 15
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
