"""Flow cytometer lens 13x NA 0.94 with a glued half ball lens, design 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.39  # no value depends on it
DISTANCE = 0.125  # of the object
OBJECT_INDEX = 1.333

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 1.0, 1.458),  # 1
    (0.0, 1.9, 1.458),
    (-2.0, 1.0, None),
    (-12.15, 3.0, 1.516),
    (-8.0, 0.5, None),  # 5
    (-12.15, 3.25, 1.516),
    (-8.0, 0.5, None),
    (-25.53, 3.5, 1.516),
    (-14.28, 0.5, None),
    (661.61, 3.5, 1.516),  # 10
    (-25.53, 0.5, None),
    (50.19, 5.5, 1.516),
    (-14.28, 5.0, 1.673),
    (14.28, 5.0, 1.516),
    (-28.2, 82.775, None),  # 15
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
