"""Endoscope zoom objective, 7 elements, 0.99 to 1.32 mm, f/5.7 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.049  # no value depends on it

POSITIONS = {  # d4, d12
    1: (1.274, 0.396),
    2: (0.167, 1.502),
}


def rows(d4, d12):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.335, 1.883),  # 1
        (1.819, 0.637, None),
        (-1.257, 0.838, 1.883),
        (-1.589, d4, None),
        (0.0, 0.067, None),  # 5
        (1.427, 0.67, 1.883),
        (1.387, 0.251, None),
        (-3.59, 0.335, 1.804),
        (-1.41, 0.243, None),
        (-12.863, 0.251, 1.95906),  # 10
        (3.069, 0.503, 1.7725),
        (-3.069, d12, None),
        (2.546, 0.335, 1.72916),
        (3.875, 0.574, None),
        (0.0, 0.75, 1.51407),  # 15
        (0.0, 0.27, 1.51),
        (0.0, 0.052, None),  # 17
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
print(json.dumps(out))
