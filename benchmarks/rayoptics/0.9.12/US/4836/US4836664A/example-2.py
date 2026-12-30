"""Copier lens, 8 elements, 100.003 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it
DISTANCE = 184.212  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (32.89, 6.963, 1.7725),  # 1
    (-156.615, 0.047, None),
    (-147.066, 4.57, 1.6134),
    (20.376, 1.233, None),
    (23.215, 1.398, 1.589),  # 5
    (18.833, 2.953, 1.48749),
    (40.777, 0.985, None),
    (0.0, 0.985, None),
    (-40.777, 2.953, 1.48749),
    (-18.833, 1.398, 1.589),  # 10
    (-23.215, 1.233, None),
    (-20.376, 4.57, 1.6134),
    (147.066, 0.047, None),
    (156.615, 6.963, 1.7725),
    (-32.89, 184.21229, None),  # 15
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
print(json.dumps(out))
