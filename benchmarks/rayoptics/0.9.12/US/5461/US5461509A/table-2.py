"""Relay for a rigid endoscope, 1:1, symmetric, with rod lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-22.8, 1.0, 1.82),  # 1
    (-4.1, 0.6, 1.47),
    (0.0, 24.0, 1.58),
    (0.0, 0.8, 1.59),
    (-5.7, 0.6, 1.74),  # 5
    (-9.7, 4.9, None),
    (9.7, 0.6, 1.74),
    (5.7, 0.8, 1.59),
    (0.0, 24.0, 1.58),
    (0.0, 0.6, 1.47),  # 10
    (4.1, 1.0, 1.82),
    (22.8, 2.053751, None),  # 12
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
