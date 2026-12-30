"""Projection zoom lens, 18 elements, 1.453 to 1 mm, f/2.5 to 2.325. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d10, d12, d14, d21, d33, d41
    1: (0.322, 0.276, 0.109, 1.164, 0.235, 1.095, 0.011),
    2: (0.322, 0.408, 0.546, 0.595, 0.741, 0.589, 0.011),
    3: (0.322, 0.652, 0.829, 0.068, 1.235, 0.095, 0.011),
}


def rows(d8, d10, d12, d14, d21, d33, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (2.825, 0.332, 1.58913),  # 1
        (0.0, 0.007, None),
        (4.542, 0.115, 1.497),
        (1.276, 0.431, None),
        (0.0, 0.091, 1.497),  # 5
        (2.288, 0.385, None),
        (-1.835, 0.08, 1.7552),
        (16.304, d8, None),
        (-3.393, 0.177, 1.56732),
        (-1.593, d10, None),  # 10
        (3.531, 0.166, 1.58913),
        (0.0, d12, None),
        (3.36, 0.15, 1.834),
        (0.0, d14, None),
        (3.327, 0.071, 1.437),  # 15
        (1.281, 0.2, None),
        (-1.617, 0.071, 1.497),
        (3.85, 0.69, None),
        (5.551, 0.133, 1.70154),
        (-3.143, 0.221, None),  # 20
        (0.0, d21, None),
        (-3.47, 0.146, 1.497),
        (-1.3, 0.066, None),
        (-1.214, 0.066, 1.8061),
        (-6.632, 0.093, None),  # 25
        (7.8, 0.172, 1.497),
        (-2.194, 0.211, None),
        (0.0, 0.155, 1.497),
        (-2.827, 0.349, None),
        (0.0, 0.077, 1.8061),  # 30
        (2.203, 0.08, None),
        (2.865, 0.168, 1.497),
        (-6.632, d33, None),
        (4.052, 0.121, 1.497),
        (-39.194, 0.137, None),  # 35
        (2.609, 0.15, 1.497),
        (0.0, 0.398, None),
        (0.0, 2.576, 1.5168),
        (0.0, 0.111, None),
        (0.0, 0.066, 1.48749),  # 40
        (0.0, d41, None),  # 41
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
