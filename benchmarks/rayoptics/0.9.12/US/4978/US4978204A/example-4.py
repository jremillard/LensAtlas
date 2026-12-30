"""Zoom lens, 11 elements, 39 to 102 mm, f/4 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20
    1: (3.5, 13.26, 8.799962),
    2: (10.984, 5.776, 28.996861),
    3: (14.458, 2.302, 49.286025),
}


def rows(d6, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-70.0, 1.5, 1.834),  # 1
        (48.131, 0.338, None),
        (43.517, 5.338, 1.58913),
        (-43.517, 0.1, None),
        (31.486, 3.153, 1.58913),  # 5
        (164.56, d6, None),
        (-25.613, 1.2, 1.83481),
        (21.482, 3.109, 1.80518),
        (-83.963, 6.198, None),
        (50.639, 6.7, 1.51633),  # 10
        (-11.927, 1.35, 1.80518),
        (-22.599, 0.1, None),
        (175.675, 2.0, 1.58913),
        (-35.086, d14, None),
        (-134.181, 3.981, 1.80518),  # 15
        (-23.348, 1.701, None),
        (-23.82, 1.3, 1.834),
        (275.596, 3.972, None),
        (-15.441, 1.4, 1.7725),
        (-60.088, d20, None),  # 20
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
