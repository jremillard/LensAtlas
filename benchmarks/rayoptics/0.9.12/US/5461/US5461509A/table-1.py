"""Relay for a rigid endoscope, 1:1, symmetric, without rod lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-6.39, 0.6, 1.53),  # 1
    (-83.7, 1.0, 1.79),
    (-6.89, 19.5, None),
    (17.18, 0.6, 1.71),
    (7.3, 1.0, 1.59),  # 5
    (-37.01, 12.3, None),
    (37.01, 1.0, 1.59),
    (-7.3, 0.6, 1.71),
    (-17.18, 19.5, None),
    (6.89, 1.0, 1.79),  # 10
    (83.7, 0.6, 1.53),
    (6.39, 2.698972, None),  # 12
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
