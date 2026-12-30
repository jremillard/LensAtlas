"""Zoom lens, 11 elements, 1 to 3 mm, f/2.5 to 2.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d23, d25
    1: (0.12, 2.54, 0.91, 0.2, 0.814084),
    2: (1.15, 1.51, 0.69, 0.41, 0.818851),
    3: (2.26, 0.4, 0.4, 0.71, 0.810108),
}


def rows(d6, d12, d15, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (61.318, 0.2, 1.761821),  # 1
        (4.094, 0.12, None),
        (5.177, 0.46, 1.696797),
        (129.124, 0.04, None),
        (3.922, 0.5, 1.882997),  # 5
        (28.3, d6, None),
        (4.707, 0.14, 1.834807),
        (0.992, 0.42, None),
        (-5.057, 0.14, 1.603112),
        (2.278, 0.04, None),  # 10
        (1.676, 0.36, 1.846659),
        (6.625, d12, None),
        (0.0, 0.24, None),
        (26.002, 0.24, 1.834807),
        (-5.311, d15, None),  # 15
        (1.58, 0.42, 1.772499),
        (-19.908, 0.12, None),
        (-4.156, 0.4, 1.846659),
        (1.549, 0.2, None),
        (117.585, 0.36, 1.696797),  # 20
        (-2.569, 0.04, None),
        (2.658, 0.4, 1.603112),
        (-8.135, d23, None),
        (0.0, 1.0, 1.51633),
        (0.0, d25, None),  # 25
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
