"""Zoom projector lens 15.33 to 18.18 mm F/2, embodiment 13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 17
EPD = 0.77  # no value depends on it

POSITIONS = {  # d10, d19, d22, d26, d31
    1: (15.68, 1.96, 1.59, 4.39, 1.0),
    2: (9.77, 2.4, 6.58, 4.66, 1.2),
    3: (3.86, 3.17, 11.25, 4.92, 1.41),
}


def rows(d10, d19, d22, d26, d31):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (184.132, 4.0, 1.69948),  # 1
        (-872.355, 0.15, None),
        (84.775, 1.8, 1.62528),
        (23.975, 7.17, None),
        (-211.644, 1.6, 1.62528),  # 5
        (48.306, 5.6, None),
        (-61.699, 1.6, 1.62528),
        (101.726, 3.2, None),
        (-385.395, 6.0, 1.83876),
        (-46.991, d10, None),  # 10
        (45.539, 5.0, 1.60678),
        (-127.159, 14.89, None),
        (33.093, 1.4, 1.69948),
        (15.846, 18.65, None),
        (-55.612, 3.0, 1.65174),  # 15
        (-37.978, 3.6, None),
        (0.0, 0.0, None),
        (302.145, 3.5, 1.6612),
        (-27.672, d19, None),
        (-25.714, 0.85, 1.83876),  # 20
        (58.863, 5.5, 1.51805),
        (-20.616, d22, None),
        (-27.086, 1.4, 1.83876),
        (40.77, 0.15, None),
        (34.874, 4.0, 1.81185),  # 25
        (-63.73, d26, None),
        (-592.565, 2.0, 1.81185),
        (29.177, 0.27, None),
        (31.438, 14.07, 1.60524),
        (-18.442, 1.4, 1.81185),  # 30
        (-34.49, d31, None),
        (157.034, 5.71, 1.85415),
        (-57.974, 1.0, None),
        (0.0, 60.0, 1.74753),
        (0.0, 6.0, 1.51805),  # 35
        (0.0, 9.991238, None),  # 36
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
