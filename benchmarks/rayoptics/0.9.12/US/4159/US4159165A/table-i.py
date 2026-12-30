"""Zoom lens, 9 elements, 24.5 to 47 mm, f/3.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d17
    1: (25.302, 40.086843),
    2: (0.63, 60.218683),
}


def rows(d8, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (138.914, 4.311, 1.723),  # 1
        (5555.863, 0.1, None),
        (81.344, 3.494, 1.743),
        (19.449, 9.955, None),
        (243.412, 2.5, 1.62),  # 5
        (28.774, 3.383, None),
        (28.163, 4.0, 1.757),
        (59.412, d8, None),
        (45.909, 11.122, 1.582),
        (-19.127, 2.1, 1.785),  # 10
        (-45.507, 2.0, None),
        (19.705, 3.5, 1.593),
        (144.587, 1.814, None),
        (-226.943, 4.305, 1.785),
        (19.181, 2.922, None),  # 15
        (158.438, 2.193, 1.804),
        (-35.46, d17, None),  # 17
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
print(json.dumps(out))
