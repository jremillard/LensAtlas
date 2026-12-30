"""Microfilm reader zoom lens 62.9 to 132.9 mm, 6.5 to 14 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13
    1: (17.336, 4.055),
    2: (4.075, 47.293),
}


def rows(d8, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (19.146, 7.6, 1.6935),  # 1
        (-21.208, 1.5, 1.7859),
        (28.652, 16.75, None),
        (-216.043, 6.8, 1.48749),
        (-13.501, 2.0, 1.835),  # 5
        (-33.758, 0.2, None),
        (27.871, 4.9, 1.48749),
        (-354.527, d8, None),
        (-65.515, 2.3, 1.7725),
        (28.767, 4.48, 1.7847),  # 10
        (-312.853, 2.3, None),
        (-29.315, 2.5, 1.64),
        (0.0, d13, None),  # 13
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
