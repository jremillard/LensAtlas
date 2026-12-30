"""Zoom lens, 10 elements, 28.8 to 48.9 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d20
    1: (26.35, 38.035),
    2: (11.42, 45.582),
    3: (4.43, 51.579),
}


def rows(d8, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (99.2, 3.5, 1.58913),  # 1
        (-408.0, 0.1, None),
        (178.938, 1.7, 1.8061),
        (18.0, 6.02, None),
        (245.958, 1.5, 1.63854),  # 5
        (53.7, 0.1, None),
        (25.294, 3.18, 1.80518),
        (60.5, d8, None),
        (56.177, 1.94, 1.7725),
        (-123.98, 0.1, None),  # 10
        (17.541, 2.0, 1.7725),
        (53.2, 0.77, None),
        (40.04, 1.48, 1.51633),
        (31.9, 1.87, None),
        (-85.725, 2.69, 1.80518),  # 15
        (17.608, 2.22, None),
        (158.0, 2.8, 1.56013),
        (-23.537, 0.1, None),
        (-94.05, 2.0, 1.51633),
        (-45.2, d20, None),  # 20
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
