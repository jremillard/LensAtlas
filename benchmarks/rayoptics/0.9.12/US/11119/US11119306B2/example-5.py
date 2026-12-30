"""Endoscope objective, 6 elements, 2.39 mm, f/2.354. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 12
EPD = 0.12  # no value depends on it
DISTANCE = 0.6  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.4, 1.51825),  # 1
    (0.0, 1.0, None),
    (0.0, 1.68, 1.55098),
    (0.0, 0.7, None),
    (0.0, 0.65, 1.88815),  # 5
    (-5.47, 0.08, None),
    (7.242, 1.3, 1.59143),
    (-2.526, 0.5, 1.85504),
    (-11.281, 0.18, None),
    (7.543, 3.06, 1.73234),  # 10
    (-7.543, 0.65, None),
    (0.0, 0.03, None),
    (0.0, 0.3, 1.523),
    (0.0, 0.56, None),
    (3.853, 1.9, 1.88815),  # 15
    (0.0, 0.13, None),
    (-2.762, 0.5, 1.88815),
    (0.0, 0.73, None),
    (0.0, 0.45, 1.51825),
    (0.0, 0.4, 1.51825),  # 20
    (0.0, 0.0, None),  # 21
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
