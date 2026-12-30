"""Telephoto lens with focusing by one inner group, 7 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (2.25, 40.4835),
    2: (10.208, 32.5261),
}


def rows(d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (66.6001, 3.625, 1.48749),  # 1
        (-33.1516, 2.089, None),
        (-28.6739, 1.25, 1.8061),
        (-316.5437, 0.125, None),
        (41.3109, 3.25, 1.48749),  # 5
        (-57.4105, 24.974, None),
        (12.8482, 0.875, 1.713),
        (22.5379, 0.125, None),
        (22.9059, 0.5, 1.5725),
        (10.4573, d10, None),  # 10
        (37.1996, 0.75, 1.7552),
        (96.1965, 0.125, None),
        (86.0176, 0.625, 1.713),
        (19.462, d14, None),  # 14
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
out["track_1"] = None  # this program cannot calculate it
out["track_2"] = None  # this program cannot calculate it
print(json.dumps(out))
