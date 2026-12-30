"""Telephoto lens, 9 elements, 1 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.51139, 0.06001, 1.78287),  # 1
    (2.40931, 0.00667, None),
    (0.23958, 0.09334, 1.49845),
    (0.75431, 0.02333, 1.66922),
    (0.18166, 0.04, None),  # 5
    (0.30732, 0.04, 1.49845),
    (0.69148, 0.03334, None),
    (5.43649, 0.012, 1.72233),
    (0.11616, 0.04, 1.75345),
    (0.28341, 0.17712, None),  # 10
    (0.91775, 0.06667, 1.56433),
    (-0.34185, 0.01253, None),
    (-0.19603, 0.03334, 1.80263),
    (-1.37203, 0.08001, 1.80811),
    (-0.25291, 0.4627136, None),  # 15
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
out["f1"] = focal_length(build(ROWS[0:7]))
out["f2"] = focal_length(build(ROWS[7:10]))
out["f3"] = focal_length(build(ROWS[10:15]))
print(json.dumps(out))
