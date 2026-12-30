"""Zoom lens, 10 elements, 29 to 87 mm, f/3.8 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d15, d19
    1: (35.01, 2.505, 10.22, 36.67043),
    2: (11.47, 6.175, 6.55, 51.325733),
    3: (0.8, 10.945, 1.78, 70.356518),
}


def rows(d6, d11, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (45.848, 1.38, 1.6968),  # 1
        (21.416, 8.19, None),
        (399.56, 1.38, 1.6968),
        (32.74, 0.3, None),
        (27.698, 3.65, 1.84666),  # 5
        (46.854, d6, None),
        (26.168, 3.52, 1.618),
        (-60.336, 0.1, None),
        (28.788, 3.46, 1.65412),
        (-26.12, 1.3, 1.80518),  # 10
        (50.494, d11, None),
        (0.0, 1.495, None),
        (-65.828, 2.3, 1.80518),
        (-15.0, 1.5, 1.762),
        (49.879, d15, None),  # 15
        (-226.089, 2.97, 1.7725),
        (-20.875, 1.02, None),
        (-14.696, 1.3, 1.80518),
        (-22.192, d19, None),  # 19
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
