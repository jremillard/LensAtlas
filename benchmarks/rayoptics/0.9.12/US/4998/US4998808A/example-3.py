"""Zoom lens, 9 elements, 36.044 to 78.007 mm, f/3.6 to 7.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (10.8398, 9.378845),
    2: (4.8908, 27.627916),
    3: (1.5848, 49.57671),
}


def rows(d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (17.433, 2.9, 1.53172),  # 1
        (64.652, 1.8, None),
        (-28.785, 2.0, 1.79631),
        (18.781, 2.0, None),
        (32.171, 4.5, 1.60342),  # 5
        (-54.513, 0.6, None),
        (39.143, 4.6, 1.56883),
        (-10.223, 1.7, 1.79504),
        (-16.962, 2.6064, None),
        (145.857, 1.2, 1.60311),  # 10
        (-145.856, d11, None),
        (-37.346, 2.7, 1.79504),
        (-16.086, 1.7, None),
        (-15.768, 1.2, 1.80384),
        (-37.517, 2.3, None),  # 15
        (-14.368, 1.3, 1.79668),
        (-63.175, d17, None),  # 17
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
