"""Zoom lens, 10 elements, 29 to 87 mm, f/3.7 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d18
    1: (35.76, 4.15, 9.15, 36.677923),
    2: (12.14, 7.31, 5.99, 51.731814),
    3: (1.2, 11.46, 1.84, 71.504795),
}


def rows(d6, d11, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (54.545, 1.5, 1.6968),  # 1
        (22.369, 7.93, None),
        (777.868, 1.3, 1.58913),
        (34.106, 0.7, None),
        (28.951, 3.45, 1.84666),  # 5
        (44.321, d6, None),
        (25.401, 3.78, 1.58913),
        (-57.053, 0.1, None),
        (32.554, 4.26, 1.5569),
        (-26.669, 2.2, 1.80518),  # 10
        (164.411, d11, None),
        (-48.22, 2.5, 1.80518),
        (-15.0, 1.1, 1.72),
        (43.891, d14, None),
        (-264.346, 3.35, 1.7725),  # 15
        (-19.417, 0.9, None),
        (-14.553, 1.2, 1.80518),
        (-23.594, d18, None),  # 18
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
out["bf"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
