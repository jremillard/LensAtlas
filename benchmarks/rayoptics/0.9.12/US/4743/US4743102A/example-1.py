"""Microfilm reader zoom lens 36.7 to 73.4 mm, 12 to 24 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13
    1: (27.896, 46.409),
    2: (2.0, 72.403),
}


def rows(d6, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-89.628, 1.2, 1.834),  # 1
        (24.806, 0.98, None),
        (-64.012, 1.2, 1.834),
        (-297.992, 2.55, None),
        (43.005, 2.1, 1.74077),  # 5
        (-69.773, d6, None),
        (97.97, 2.2, 1.7725),
        (-76.2, 0.11, None),
        (19.253, 7.99, 1.48749),
        (-29.94, 6.9, 1.64769),  # 10
        (17.797, 1.26, None),
        (691.83, 1.8, 1.7725),
        (-45.909, d13, None),  # 13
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
