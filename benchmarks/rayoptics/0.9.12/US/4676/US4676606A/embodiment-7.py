"""Relay lens for a rigid endoscope, natural size. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 21.505  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (23.703, 1.671, 1.6968),  # 1
    (-35.209, 0.125, None),
    (6.018, 4.825, 1.6968),
    (0.0, 1.532, 1.74),
    (2.467, 4.023, None),  # 5
    (-2.467, 1.532, 1.74),
    (0.0, 4.825, 1.6968),
    (-6.018, 0.686, None),
    (-23.448, 4.101, 1.788),
    (-12.841, 5.186, None),  # 10
    (12.841, 4.101, 1.788),
    (23.448, 0.686, None),
    (6.018, 4.825, 1.6968),
    (0.0, 1.532, 1.74),
    (2.467, 4.023, None),  # 15
    (-2.467, 1.532, 1.74),
    (0.0, 4.825, 1.6968),
    (-6.018, 0.125, None),
    (35.209, 1.671, 1.6968),
    (-23.703, 21.505, None),  # 20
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["f_half"] = focal_length(build(ROWS[10:20]))
print(json.dumps(out))
