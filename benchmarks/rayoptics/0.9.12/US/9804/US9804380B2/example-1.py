"""Endoscope objective for use in water, 6 elements, 0.717 mm, f/5.528. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.036  # no value depends on it
OBJECT_INDEX = 1.333

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.25, 1.7682),  # 1
    (0.639, 0.49, None),
    (-3.157, 0.3, 2.0033),
    (0.0, 0.03, None),
    (0.0, 1.0, 1.58913),  # 5
    (-0.961, 0.08, None),
    (0.0, 0.3, 1.521),
    (0.0, 0.03, None),
    (0.0, 0.52, 1.883),
    (-2.484, 0.05, None),  # 10
    (2.665, 0.83, 1.58913),
    (-1.869, 0.3, 1.95906),
    (0.0, 0.42, None),
    (0.0, 1.3, 1.51633),  # 14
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
lens = build(ROWS, front=OBJECT_INDEX)
out["f"] = focal_length(lens)
print(json.dumps(out))
