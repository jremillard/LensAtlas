"""Zoom lens, 8 elements, 19.8 to 10.2 mm, f/1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d4, d8, d19
    1: (10.986, 2.9, 1.871245),
    2: (6.035, 9.199, 1.871276),
    3: (1.0, 12.498, 1.871429),
}


def rows(d4, d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (25.257, 1.3, 1.84666),  # 1
        (17.622, 1.2, None),
        (22.411, 4.0, 1.713),
        (-93.886, d4, None),
        (-92.158, 1.0, 1.713),  # 5
        (8.784, 1.7, None),
        (8.968, 2.3, 1.84666),
        (10.778, d8, None),
        (0.0, 1.5, None),
        (9.969, 3.5, 1.78831),  # 10
        (-40.726, 2.2, None),
        (-11.211, 3.4, 1.84666),
        (12.178, 0.8, None),
        (88.258, 3.2, 1.78831),
        (-11.86, 0.1, None),  # 15
        (11.261, 3.1, 1.78831),
        (38.959, 2.0, None),
        (0.0, 8.6, 1.5168),
        (0.0, d19, None),  # 19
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
