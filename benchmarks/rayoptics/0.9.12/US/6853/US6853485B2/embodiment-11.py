"""Whole endoscope with three relays, 10 pieces of glass or plastic, 60 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it
DISTANCE = 12.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1, None),  # 1
    (0.0, 4.5, 1.8126),
    (0.0, 2.0, 1.7762),
    (-4.3, 0.2, None),
    (38.0, 1.5, 1.7762),  # 5
    (-14.0, 15.0, None),
    (0.0, 1.6, 1.7762),
    (-14.0, 27.0, None),
    (50.0, 1.2, 1.855),
    (4.5, 3.0, 1.4985),  # 10
    (-4.7, 28.8, None),
    (0.0, 2.0, 1.7762),
    (-11.0, 26.7, None),
    (0.0, 2.0, 1.7762),
    (-9.9, 27.3, None),  # 15
    (-14.7, 2.0, 1.7762),
    (-8.0, 40.7, None),
    (0.0, 2.0, 1.7762),
    (-20.33, 50.4, None),  # 19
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
