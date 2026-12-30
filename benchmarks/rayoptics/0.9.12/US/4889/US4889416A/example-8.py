"""Zoom lens, 10 elements, 20.32 to 30.536 mm, f/2.1 to 3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d19
    1: (16.165, 9.429229),
    2: (0.283, 15.81137),
}


def rows(d6, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (297.398, 1.5, 1.83481),  # 1
        (23.789, 6.298, None),
        (30.171, 2.404, 1.80518),
        (153.854, 0.784, None),
        (-83.71, 2.0, 1.744),  # 5
        (126.205, d6, None),
        (728.275, 2.0, 1.8061),
        (-46.157, 0.395, None),
        (31.647, 2.031, 1.834),
        (82.118, 0.2, None),  # 10
        (16.752, 5.304, 1.7859),
        (-29.718, 1.4, 1.84666),
        (16.103, 6.412, None),
        (30.185, 1.81, 1.78472),
        (12.955, 4.425, None),  # 15
        (20.482, 5.959, 1.834),
        (-35.103, 1.987, None),
        (-22.792, 2.0, 1.69895),
        (-107.339, d19, None),  # 19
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
