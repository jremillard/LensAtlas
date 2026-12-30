"""Telephoto lens, 8 elements, 1 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.43421, 0.07249, 1.79226),  # 1
    (1.35176, 0.00362, None),
    (0.73181, 0.10903, 1.80689),
    (0.24698, 0.02175, None),
    (0.29572, 0.05075, 1.75844),  # 5
    (1.25058, 0.029, None),
    (-2.12955, 0.0145, 1.56181),
    (0.18124, 0.029, 1.76255),
    (0.27597, 0.23372, None),
    (0.93143, 0.06524, 1.51357),  # 10
    (-0.38702, 0.029, None),
    (-0.26259, 0.03562, 1.76859),
    (-1.12665, 0.06835, 1.80984),
    (-0.33502, 0.6127149, None),  # 14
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
out["f1"] = focal_length(build(ROWS[0:6]))
out["f2"] = focal_length(build(ROWS[6:9]))
out["f3"] = focal_length(build(ROWS[9:14]))
print(json.dumps(out))
