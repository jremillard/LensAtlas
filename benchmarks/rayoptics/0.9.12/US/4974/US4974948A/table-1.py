"""Reproduction lens, 7 elements, 39.149 to 40.721 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d13
    1: (2.05, 19.52138),
    2: (4.92, 18.23623),
    3: (7.81, 17.26816),
}


def rows(d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (22.28, 3.29, 1.8044),  # 1
        (52.26, 0.1, None),
        (13.14, 4.7, 1.79952),
        (39.37, 1.1, 1.80518),
        (8.69, 11.14, None),  # 5
        (-9.41, 1.7, 1.80518),
        (-13.36, 0.2, None),
        (-44.38, 3.52, 1.6968),
        (-14.9, 0.1, None),
        (41.2, 4.0, 1.6968),  # 10
        (42.56, d11, None),
        (-391.39, 2.5, 1.713),
        (-76.59, d13, None),  # 13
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
