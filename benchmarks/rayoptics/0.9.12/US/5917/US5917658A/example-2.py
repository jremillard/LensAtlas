"""Zoom lens, 17 elements, 80.5 to 196.6 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d14, d19, d32
    1: (4.028, 13.674, 29.021, 14.02, 41.38516),
    2: (28.511, 9.068, 19.031, 4.13, 41.392823),
    3: (45.481, 8.25, 2.22, 4.781, 41.397935),
}


def rows(d5, d12, d14, d19, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (125.8722, 2.65, 1.74077),  # 1
        (79.8317, 12.19, 1.497),
        (-441.2787, 0.15, None),
        (107.9894, 7.07, 1.43875),
        (980.0111, d5, None),  # 5
        (-418.3135, 1.85, 1.72),
        (115.9507, 0.827, None),
        (158.1502, 1.85, 1.70154),
        (41.7474, 8.642, 1.84666),
        (-175.7302, 0.1, None),  # 10
        (-505.6635, 1.65, 1.83481),
        (60.4107, d12, None),
        (-57.649, 1.85, 1.8044),
        (739.805, d14, None),
        (-2528.9515, 3.68, 1.7725),  # 15
        (-116.1073, 0.12, None),
        (89.9955, 8.0, 1.497),
        (-55.9794, 1.85, 1.80518),
        (-200.8718, d19, None),
        (0.0, 1.58, None),  # 20
        (58.7259, 8.045, 1.7725),
        (377.6569, 18.852, None),
        (-579.0489, 4.459, 1.6668),
        (38.5508, 0.12, None),
        (28.4188, 4.08, 1.48749),  # 25
        (58.6745, 10.678, None),
        (67.7937, 3.761, 1.80518),
        (-1826.1372, 18.098, None),
        (-23.2205, 1.65, 1.63636),
        (-61.6604, 0.12, None),  # 30
        (100.4474, 3.855, 1.8044),
        (-317.4629, d32, None),  # 32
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
