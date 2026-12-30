"""Zoom lens, 11 elements, 39.02 to 102.02 mm, f/4 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20
    1: (3.2, 13.84, 8.746776),
    2: (8.78, 5.92, 30.511985),
    3: (13.93, 2.0, 49.725928),
}


def rows(d6, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-69.545, 1.5, 1.834),  # 1
        (45.086, 0.0, None),
        (45.086, 5.36, 1.58913),
        (-38.751, 0.1, None),
        (29.731, 3.28, 1.51633),  # 5
        (366.188, d6, None),
        (-24.887, 1.2, 1.83481),
        (20.863, 3.15, 1.80518),
        (-83.189, 6.54, None),
        (70.905, 6.37, 1.51821),  # 10
        (-11.989, 1.35, 1.80518),
        (-22.083, 0.1, None),
        (156.086, 2.0, 1.58913),
        (-35.469, d14, None),
        (-152.335, 2.99, 1.80518),  # 15
        (-26.975, 2.69, None),
        (-25.935, 1.3, 1.834),
        (243.658, 3.85, None),
        (-16.323, 1.4, 1.7725),
        (-62.877, d20, None),  # 20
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
