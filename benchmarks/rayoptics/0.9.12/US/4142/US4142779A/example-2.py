"""Zoom lens, 10 elements, 28.781 to 49 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d20
    1: (27.37, 40.482),
    2: (11.797, 49.083),
    3: (4.46, 55.984),
}


def rows(d8, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (89.072, 3.5, 1.58913),  # 1
        (-3054.716, 0.1, None),
        (107.95, 1.7, 1.8061),
        (19.03, 6.76, None),
        (-230.929, 1.5, 1.64),  # 5
        (65.867, 2.79, None),
        (32.889, 3.18, 1.80518),
        (88.2, d8, None),
        (77.394, 1.94, 1.7725),
        (-105.52, 0.1, None),  # 10
        (21.38, 2.0, 1.7725),
        (40.674, 3.37, None),
        (37.468, 2.0, 1.51633),
        (87.373, 1.65, None),
        (-69.12, 3.54, 1.80518),  # 15
        (21.58, 2.44, None),
        (251.725, 3.0, 1.56013),
        (-26.946, 0.1, None),
        (-418.582, 2.0, 1.51633),
        (-54.0, d20, None),  # 20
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
