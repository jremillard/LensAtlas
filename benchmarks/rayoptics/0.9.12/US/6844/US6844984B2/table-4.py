"""Zoom projection lens for a picture chip, 25.8 to 30 mm, F/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13
    1: (5.95, 18.19),
    2: (2.57, 21.55),
}


def rows(d6, d13):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (64.11, 1.7, 1.67402),  # 1
        (15.05, 4.59, None),
        (19.17, 2.8, 1.65222),
        (56.56, 1.75, None),
        (-89.83, 1.54, 1.48914),  # 5
        (45.05, d6, None),
        (16.13, 6.46, 1.70824),
        (11.93, 1.4, None),
        (21.84, 2.6, 1.80832),
        (-79.02, 0.1, None),  # 10
        (13.81, 4.24, 1.80832),
        (-17.01, 1.3, 1.71142),
        (10.1, d13, None),
        (35.42, 7.9, 1.67341),
        (-348.47, 6.1, None),  # 15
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
print(json.dumps(out))
