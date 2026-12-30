"""Projection zoom lens, 19 elements, 1.522 to 1 mm, f/2.5 to 2.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 0.05  # no value depends on it

POSITIONS = {  # d10, d12, d16, d18, d25, d37, d43
    1: (0.259, 1.641, 0.96, 1.224, 1.206, 1.547, 0.014),
    2: (0.259, 2.533, 0.642, 0.666, 1.876, 0.86, 0.015),
    3: (0.259, 3.643, 0.052, 0.23, 2.349, 0.303, 0.015),
}


def rows(d10, d12, d16, d18, d25, d37, d43):
    """Surfaces 1 to 43: radius (0 is flat), thickness, index."""
    return [
        (4.44, 0.406, 1.5168),  # 1
        (45.136, 0.028, None),
        (4.002, 0.155, 1.72342),
        (2.02, 0.419, None),
        (6.503, 0.128, 1.497),  # 5
        (2.353, 0.35, None),
        (-1235.04, 0.111, 1.497),
        (3.502, 0.461, None),
        (-2.449, 0.107, 1.69895),
        (262.713, d10, None),  # 10
        (-4.159, 0.203, 1.6727),
        (-2.227, d12, None),
        (22.59, 0.101, 1.72825),
        (3.907, 0.055, None),
        (3.854, 0.273, 1.5168),  # 15
        (-4.966, d16, None),
        (4.674, 0.18, 1.8061),
        (-11.801, d18, None),
        (-3.812, 0.08, 1.497),
        (2.191, 0.592, None),  # 20
        (-2.448, 0.118, 1.437),
        (-7.779, 0.097, None),
        (4.671, 0.244, 1.54072),
        (-3.045, 0.114, None),
        (0.0, d25, None),  # 25
        (-14.307, 0.162, 1.437),
        (-2.42, 0.095, None),
        (-1.962, 0.096, 1.8061),
        (0.0, 0.097, None),
        (7.39, 0.249, 1.437),  # 30
        (-2.745, 0.135, None),
        (5.59, 0.232, 1.497),
        (-3.983, 0.028, None),
        (90.944, 0.094, 1.8061),
        (2.47, 0.137, None),  # 35
        (4.279, 0.211, 1.497),
        (-6.144, d37, None),
        (2.677, 0.293, 1.497),
        (-68.387, 0.511, None),
        (0.0, 3.306, 1.5168),  # 40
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
