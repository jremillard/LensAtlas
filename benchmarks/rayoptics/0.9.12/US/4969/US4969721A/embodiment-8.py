"""Zoom lens, 10 elements, 9.27 to 26.19 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d9, d11, d25
    1: (0.6, 0.93, 13.4, 0.252791),
    2: (7.416, 2.414, 5.1, 0.253003),
    3: (12.83, 0.8, 1.3, 0.252967),
}


def rows(d4, d9, d11, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (21.0708, 1.6, 1.84666),  # 1
        (15.4497, 0.3, None),
        (16.3292, 5.7, 1.6968),
        (709.5292, d4, None),
        (55.3981, 0.9, 1.6968),  # 5
        (8.3563, 2.4, None),
        (-17.9562, 0.9, 1.6968),
        (11.8475, 1.9, 1.84666),
        (45.7885, d9, None),
        (33.3223, 1.5, 1.6968),  # 10
        (-174.6557, d11, None),
        (0.0, 1.5, None),
        (10.8481, 5.2096, 1.7495),
        (-17.7465, 0.21, None),
        (-11.3031, 0.944, 1.84666),  # 15
        (11.3031, 2.9153, None),
        (47.7945, 3.5, 1.6968),
        (-12.0729, 0.15, None),
        (40.1164, 2.0, 1.6968),
        (-50.1483, 4.95, None),  # 20
        (0.0, 9.8, 1.51633),
        (0.0, 5.1, 1.54771),
        (0.0, 1.21, None),
        (0.0, 0.6, 1.48749),
        (0.0, d25, None),  # 25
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
