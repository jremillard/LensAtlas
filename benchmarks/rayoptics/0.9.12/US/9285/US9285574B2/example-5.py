"""Projection zoom lens, 19 elements, 1.522 to 1 mm, f/2.5 to 2.491. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 0.05  # no value depends on it

POSITIONS = {  # d10, d12, d16, d18, d25, d37, d43
    1: (0.269, 1.894, 1.443, 1.148, 0.928, 0.987, 0.013),
    2: (0.269, 2.963, 0.905, 0.618, 1.474, 0.441, 0.014),
    3: (0.269, 4.164, 0.099, 0.223, 1.858, 0.057, 0.014),
}


def rows(d10, d12, d16, d18, d25, d37, d43):
    """Surfaces 1 to 43: radius (0 is flat), thickness, index."""
    return [
        (4.91, 0.396, 1.5168),  # 1
        (1339.51, 0.009, None),
        (5.037, 0.173, 1.6727),
        (2.11, 0.386, None),
        (7.338, 0.142, 1.497),  # 5
        (2.528, 0.373, None),
        (-30.911, 0.124, 1.497),
        (4.2, 0.471, None),
        (-2.299, 0.113, 1.6727),
        (38.486, d10, None),  # 10
        (-5.249, 0.262, 1.6727),
        (-2.25, d12, None),
        (7.878, 0.121, 1.6727),
        (2.937, 0.06, None),
        (2.983, 0.324, 1.5168),  # 15
        (-6.378, d16, None),
        (4.835, 0.176, 1.72342),
        (-9.197, d18, None),
        (-4.453, 0.084, 1.437),
        (1.797, 0.312, None),  # 20
        (-2.849, 0.083, 1.497),
        (-11.462, 0.212, None),
        (2.965, 0.231, 1.54814),
        (-5.007, 0.006, None),
        (0.0, d25, None),  # 25
        (9.243, 0.17, 1.437),
        (-2.865, 0.197, None),
        (-2.003, 0.081, 1.8061),
        (3.403, 0.096, None),
        (5.836, 0.201, 1.497),  # 30
        (-2.985, 0.5, None),
        (5.188, 0.336, 1.497),
        (-2.288, 0.006, None),
        (29.139, 0.109, 1.8061),
        (2.388, 0.119, None),  # 35
        (3.426, 0.204, 1.497),
        (-13.106, d37, None),
        (2.625, 0.226, 1.497),
        (-77.078, 0.511, None),
        (0.0, 3.307, 1.5168),  # 40
        (0.0, 0.142, None),
        (0.0, 0.085, 1.48749),
        (0.0, d43, None),  # 43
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
