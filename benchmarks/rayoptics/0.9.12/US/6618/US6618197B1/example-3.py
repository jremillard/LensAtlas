"""Camera lens, 14 elements, 392.8801 mm, f/5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (131.613, 9.2, 1.48749),  # 1
    (-219.056, 1.0, None),
    (108.295, 6.5, 1.43875),
    (970.501, 2.5, None),
    (-297.101, 3.7, 1.7859),  # 5
    (192.71, 52.5, None),
    (73.951, 6.0, 1.497),
    (1533.077, 0.3, None),
    (68.549, 3.5, 1.60311),
    (46.086, 27.5, None),  # 10
    (232.876, 2.6, 1.80518),
    (-1202.204, 2.0, 1.6968),
    (72.946, 35.0, None),
    (47.733, 1.7, 1.84666),
    (31.099, 6.0, 1.51823),  # 15
    (6263.704, 7.0, None),
    (83.176, 3.5, 1.84666),
    (-116.282, 1.5, 1.6968),
    (32.865, 4.7, None),
    (-63.126, 1.5, 1.7725),  # 20
    (130.872, 2.0, None),
    (65.786, 8.0, 1.6968),
    (-35.032, 1.8, 1.834),
    (-82.833, 110.0116, None),  # 24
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
