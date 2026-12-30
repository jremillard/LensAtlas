"""Zoom lens, 7 elements, 39.1 to 73.7 mm, f/3.6 to 6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11, d13
    1: (11.556, 1.594, 7.486333),
    2: (5.832, 18.781, 7.496756),
    3: (1.662, 42.369, 7.511413),
}


def rows(d7, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (13.36, 2.3, 1.7859),  # 1
        (63.655, 0.61, None),
        (-50.081, 0.8, 1.72),
        (13.301, 4.88, None),
        (38.717, 0.75, 1.84666),  # 5
        (17.815, 2.83, 1.7725),
        (-23.767, d7, None),
        (-39.399, 3.4, 1.57501),
        (-16.519, 2.745, None),
        (-14.025, 1.33, 1.713),  # 10
        (182.063, d11, None),
        (266.018, 7.58, 1.491),
        (-47.335, d13, None),  # 13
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
