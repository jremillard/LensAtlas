"""Projection zoom lens, 16 elements, 1 to 1.29 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.05  # no value depends on it

POSITIONS = {  # d14, d18, d20, d21, d30, d34
    1: (0.509, 2.143, 0.099, 0.968, 0.05, -0.01022898),
    2: (0.329, 1.628, 0.487, 0.882, 0.443, -0.01364958),
    3: (0.26, 1.208, 0.767, 0.803, 0.731, -0.01686411),
}


def rows(d14, d18, d20, d21, d30, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (3.897, 0.392, 1.804),  # 1
        (30.901, 0.008, None),
        (3.205, 0.1, 1.497),
        (1.769, 0.309, None),
        (4.786, 0.084, 1.497),  # 5
        (2.077, 0.444, None),
        (-3.079, 0.074, 1.8052),
        (7.559, 0.176, None),
        (4.512, 0.304, 1.5174),
        (-2.792, 0.008, None),  # 10
        (5.259, 0.06, 1.497),
        (1.803, 0.248, None),
        (-3.935, 0.06, 1.497),
        (2.613, d14, None),
        (3.622, 0.06, 1.8061),  # 15
        (1.953, 0.564, None),
        (3.26, 0.182, 1.699),
        (-5.59, d18, None),
        (2.944, 0.149, 1.497),
        (-18.899, d20, None),  # 20
        (0.0, d21, None),
        (2.863, 0.052, 1.5955),
        (1.773, 0.295, None),
        (-1.199, 0.058, 1.8348),
        (5.252, 0.237, 1.497),  # 25
        (-1.634, 0.006, None),
        (13.464, 0.28, 1.4388),
        (-1.668, 0.006, None),
        (8.843, 0.217, 1.497),
        (-2.69, d30, None),  # 30
        (2.788, 0.179, 1.497),
        (0.0, 1.582, None),
        (0.0, 1.538, 1.5163),
        (0.0, d34, None),  # 34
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
