"""Zoom lens, 15 elements, 29.002 to 174.06 mm, f/3.91 to 7.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d30
    1: (0.94, 22.844, 7.303, 36.545565),
    2: (18.165, 9.025, 1.711, 63.378042),
    3: (33.198, 1.065, 0.462, 78.908876),
}


def rows(d5, d13, d20, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (117.587, 2.6, 1.84666),  # 1
        (65.473, 8.25, 1.48749),
        (-194.182, 0.2, None),
        (42.496, 4.4, 1.48749),
        (139.853, d5, None),  # 5
        (97.585, 1.5, 1.7725),
        (16.151, 5.406, None),
        (-39.258, 1.3, 1.7725),
        (56.968, 0.2, None),
        (33.6, 3.7, 1.84666),  # 10
        (-56.981, 1.2, None),
        (-27.687, 1.3, 1.7725),
        (-120.737, d13, None),
        (0.0, 0.65, None),
        (55.047, 2.8, 1.497),  # 15
        (-64.602, 0.2, None),
        (49.938, 2.1, 1.56384),
        (-376.12, 1.607, None),
        (-38.597, 1.25, 1.84666),
        (-119.336, d20, None),  # 20
        (32.812, 4.169, 1.48749),
        (-161.383, 8.472, None),
        (34.934, 1.65, 1.72916),
        (23.81, 2.045, None),
        (66.58, 3.7, 1.51823),  # 25
        (-44.222, 0.15, None),
        (38.744, 5.0, 1.54814),
        (-45.77, 0.969, None),
        (-26.66, 1.5, 1.8044),
        (73.848, d30, None),  # 30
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
