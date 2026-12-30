"""Zoom lens, 9 elements, 36 to 67.9 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17
    1: (55.037, 44.910133),
    2: (0.95, 64.460687),
}


def rows(d6, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (84.606, 2.4, 1.72),  # 1
        (28.958, 10.3, None),
        (-99.294, 1.5, 1.713),
        (77.358, 2.5, None),
        (57.182, 6.0, 1.8044),  # 5
        (-202.633, d6, None),
        (89.584, 4.0, 1.62041),
        (-199.0, 0.1, None),
        (34.003, 4.0, 1.617),
        (94.166, 5.0, None),  # 10
        (40.259, 7.5, 1.62041),
        (-50.0, 1.36, 1.757),
        (109.866, 2.51, None),
        (-197.478, 1.3, 1.7552),
        (25.877, 4.5, None),  # 15
        (800.289, 4.83, 1.7859),
        (-40.588, d17, None),  # 17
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
