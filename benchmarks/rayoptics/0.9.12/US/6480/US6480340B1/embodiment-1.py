"""Zoom projection lens, 14 elements, 1 to 1.2621 mm, f/1.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d18, d27
    1: (0.29709, 0.81786, 0.16022, 0.26147, 0.1283373),
    2: (0.20199, 0.70037, 0.36905, 0.26522, 0.1283292),
    3: (0.12441, 0.55535, 0.52579, 0.33092, 0.1284836),
}


def rows(d6, d12, d15, d18, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (4.4097, 0.19098, 1.5168),  # 1
        (-4.6434, 0.00592, None),
        (2.8912, 0.05916, 1.58913),
        (0.8018, 0.3665, None),
        (-1.0893, 0.04733, 1.54072),  # 5
        (2.4663, d6, None),
        (-9.3255, 0.13158, 1.71301),
        (-1.4287, 0.15167, None),
        (1.6782, 0.15382, 1.83481),
        (-3.4423, 0.01383, None),  # 10
        (-2.5424, 0.04536, 1.51823),
        (2.7529, d12, None),
        (6.3113, 0.16004, 1.80401),
        (-1.0677, 0.03944, 1.80519),
        (-2.5112, d15, None),  # 15
        (1.2142, 0.1358, 1.78591),
        (-3.7548, 0.03353, 1.6477),
        (0.7941, d18, None),
        (-0.7641, 0.04141, 1.84667),
        (1.5141, 0.25128, 1.62041),  # 20
        (-1.0889, 0.00671, None),
        (3.0799, 0.19114, 1.84667),
        (-1.9771, 0.00592, None),
        (2.5983, 0.08118, 1.78591),
        (8.7038, 0.2, None),  # 25
        (0.0, 0.84408, 1.51633),
        (0.0, d27, None),  # 27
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
out["f_group1"] = None  # this program cannot calculate it
out["f_group2"] = None  # this program cannot calculate it
out["f_group5"] = None  # this program cannot calculate it
print(json.dumps(out))
