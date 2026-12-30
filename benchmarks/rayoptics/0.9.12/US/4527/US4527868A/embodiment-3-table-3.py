"""Telephoto lens, 10 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (60.1219, 7.9999, 1.497),  # 1
    (-158.9389, 0.1996, None),
    (45.6746, 6.3984, 1.497),
    (170.9999, 2.1976, None),
    (-246.007, 3.2008, 1.63636),  # 5
    (48.573, 14.0001, None),
    (36.0737, 4.8006, 1.7725),
    (79.1667, 2.8003, None),
    (25.9565, 2.0, 1.54072),
    (18.5907, 6.4, None),  # 10
    (252.3552, 3.2, 1.62588),
    (-45.66, 1.6, 1.58913),
    (33.7926, 13.1999, None),
    (93.274, 3.1983, 1.734),
    (-43.1743, 1.2006, None),  # 15
    (-45.7817, 1.2, 1.58144),
    (27.9911, 2.8, 1.58913),
    (1418.8106, 31.39873, None),  # 18
]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_g1"] = focal_length(build(ROWS[0:6]))
out["f_g2"] = focal_length(build(ROWS[6:13]))
out["f_g3"] = focal_length(build(ROWS[13:18]))
print(json.dumps(out))
