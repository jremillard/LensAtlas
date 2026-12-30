"""Collecting lens for a flow cytometer, NA 1.2, about 11 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.72  # no value depends on it
DISTANCE = 0.0889  # of the object
OBJECT_INDEX = 1.333

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 1.94, 1.45857),  # 1
    (0.0, 0.1682, 1.4655),
    (0.0, 0.8, 1.5168),
    (0.0, 3.915, 1.5168),
    (-4.66, 1.5, None),  # 5
    (-16.918, 5.0, 1.5168),
    (-10.894, 1.0, None),
    (-26.836, 5.0, 1.5168),
    (-15.008, 1.0, None),
    (-103.704, 9.0, 1.5168),  # 10
    (-14.012, 3.0, 1.68893),
    (-34.38, 2.0, None),
    (123.446, 3.0, 1.68893),
    (34.38, 12.0, 1.5168),
    (-36.554, 126.731, None),  # 15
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
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
out["bf"] = focus(lens)
print(json.dumps(out))
