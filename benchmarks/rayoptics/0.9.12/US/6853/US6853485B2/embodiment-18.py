"""Whole endoscope with three relays, 26 pieces of glass or plastic, 110 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.074  # no value depends on it
DISTANCE = 8.6  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3, 1.771),  # 1
    (0.68, 0.8, None),
    (0.0, 1.863, 1.8126),
    (0.0, 0.672, 1.8126),
    (0.0, 0.728, 1.8108),  # 5
    (-1.508, 2.17, None),
    (0.0, 3.0, 1.8108),
    (0.0, 3.75, 1.8108),
    (-4.23, 0.311, None),
    (0.0, 13.7, 1.8126),  # 10
    (0.0, 0.5, None),
    (0.0, 13.7, 1.8126),
    (0.0, 1.0, 1.8126),
    (3.483, 1.2, 1.6203),
    (-6.51, 0.308, None),  # 15
    (11.05, 1.6, 1.8108),
    (0.0, 7.67, 1.8108),
    (0.0, 0.5, None),
    (0.0, 13.3, 1.8108),
    (0.0, 2.0, None),  # 20
    (0.0, 2.085, None),
    (6.83, 1.8, 1.8108),
    (0.0, 13.3, 1.8108),
    (0.0, 0.5, None),
    (0.0, 13.3, 1.8108),  # 25
    (0.0, 0.4, None),
    (7.85, 1.4, 1.8108),
    (0.0, 13.3, 1.8108),
    (0.0, 0.5, None),
    (0.0, 13.3, 1.8108),  # 30
    (0.0, 1.2, 1.8108),
    (-14.02, 2.044, None),
    (0.0, 2.044, None),
    (14.02, 1.2, 1.8108),
    (0.0, 13.3, 1.8108),  # 35
    (0.0, 0.5, None),
    (0.0, 13.3, 1.8108),
    (0.0, 1.4, 1.8108),
    (-7.85, 0.4, None),
    (0.0, 13.3, 1.8108),  # 40
    (0.0, 0.5, None),
    (0.0, 13.3, 1.8108),
    (0.0, 3.573, None),  # 43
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
