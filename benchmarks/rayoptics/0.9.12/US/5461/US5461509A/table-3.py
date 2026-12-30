"""Relay for a rigid endoscope, 1:1, symmetric, with rod lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-32.1, 0.9, 1.81),  # 1
    (-3.6, 0.7, 1.57),
    (0.0, 19.5, 1.55),
    (0.0, 0.6, 1.53),
    (9.9, 0.6, 1.85),  # 5
    (3.0, 1.0, 1.835),
    (-27.3, 11.2, None),
    (27.3, 1.0, 1.835),
    (-3.0, 0.6, 1.85),
    (-9.9, 0.6, 1.53),  # 10
    (0.0, 19.5, 1.55),
    (0.0, 0.7, 1.57),
    (3.6, 0.9, 1.81),
    (32.1, 2.584654, None),  # 14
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
out["f_FLD"] = focal_length(build(ROWS[0:3]))
print(json.dumps(out))
