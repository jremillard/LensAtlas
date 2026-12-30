"""Micro film reader printer lens, 39.59 mm, magnification 1/25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it
DISTANCE = 0.0  # of the object

POSITIONS = {  # d2, d13
    1: (998.044, 24.6343),
    2: (1018.243, 24.60219),
}


def rows(d2, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (0.0, 4.762, 1.523),  # 1
        (0.0, d2, None),
        (19.6416, 1.86, 1.648),
        (10.6482, 4.5, 1.713),
        (38.6019, 0.2, None),  # 5
        (10.1979, 2.66, 1.755),
        (7.7827, 4.662, None),
        (0.0, 6.145, None),
        (-10.3662, 1.65, 1.625),
        (-108.48, 3.21, 1.713),  # 10
        (-15.1402, 0.2, None),
        (-207.643, 3.875, 1.734),
        (-25.5152, d13, None),  # 13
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
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
