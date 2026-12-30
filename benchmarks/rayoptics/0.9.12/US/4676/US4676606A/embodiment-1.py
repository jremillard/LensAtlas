"""Relay lens for a rigid endoscope, natural size. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 14.6706  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (58.646, 2.753, 1.6968),  # 1
    (-23.009, 3.287, None),
    (9.164, 6.216, 1.6968),
    (0.0, 1.615, 1.71736),
    (3.524, 4.961, None),  # 5
    (-5.899, 1.615, 1.71736),
    (0.0, 6.222, 1.6968),
    (-9.851, 0.374, None),
    (21.179, 8.276, 1.6968),
    (-21.179, 0.374, None),  # 10
    (9.851, 6.222, 1.6968),
    (0.0, 1.615, 1.71736),
    (5.899, 4.961, None),
    (-3.524, 1.615, 1.71736),
    (0.0, 6.216, 1.6968),  # 15
    (-9.164, 3.287, None),
    (23.009, 2.753, 1.6968),
    (-58.646, 14.6706, None),  # 18
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
print(json.dumps(out))
