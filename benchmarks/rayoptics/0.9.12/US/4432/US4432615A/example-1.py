"""Zoom lens, 16 elements, 51.3 to 131.5 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d14, d28
    1: (2.1, 28.026, 9.5, 36.89824),
    2: (23.195, 5.672, 10.76, 36.896707),
    3: (34.094, 2.813, 2.72, 36.897158),
}


def rows(d5, d11, d14, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (105.47, 2.65, 1.80518),  # 1
        (50.9225, 7.4, 1.65844),
        (264.5, 0.15, None),
        (72.878, 5.0, 1.6968),
        (712.136, d5, None),  # 5
        (-443.3, 1.7, 1.7725),
        (25.942, 4.691, None),
        (-109.4, 1.6, 1.7725),
        (75.402, 1.88, None),
        (45.2119, 3.6, 1.80518),  # 10
        (-891.83, d11, None),
        (-70.0, 1.3, 1.60311),
        (146.56, 2.0, 1.60342),
        (-315.75, d14, None),
        (68.936, 3.9, 1.6968),  # 15
        (-92.5, 0.15, None),
        (58.2631, 4.838, 1.48749),
        (-48.07, 1.4, 1.7495),
        (273.93, 0.15, None),
        (26.228, 2.0, 1.7552),  # 20
        (20.342, 4.488, 1.48749),
        (53.45, 28.6, None),
        (149.3, 3.44, 1.53358),
        (-57.8764, 3.62, None),
        (-20.4571, 1.7, 1.7725),  # 25
        (-76.4693, 0.15, None),
        (67.108, 3.15, 1.54739),
        (-417.243, d28, None),  # 28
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
