"""Zoom lens, 12 elements, 39.946 to 102.429 mm, f/4.66 to 6.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d20, d24
    1: (2.237, 11.564, 19.142, 10.684078),
    2: (6.756, 7.045, 11.05, 28.279048),
    3: (10.802, 2.999, 4.1, 54.440435),
}


def rows(d6, d11, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (348.9483, 1.5, 1.84666),  # 1
        (44.3968, 0.88, None),
        (62.5952, 3.57, 1.6968),
        (-3799.1113, 0.2, None),
        (30.0416, 4.5, 1.53358),  # 5
        (-151.7917, d6, None),
        (-58.1221, 1.3, 1.7725),
        (14.6035, 2.85, 1.80518),
        (70.0508, 1.9, None),
        (-42.0914, 1.3, 1.72916),  # 10
        (-211.0582, d11, None),
        (0.0, 1.9126, None),
        (464.2233, 2.5985, 1.6393),
        (-28.1184, 0.1624, None),
        (20.4165, 3.432, 1.56873),  # 15
        (-70.3713, 1.1513, None),
        (-23.5502, 1.6178, 1.80518),
        (39.3683, 2.3623, None),
        (227.2457, 3.2322, 1.56444),
        (-18.6168, d20, None),  # 20
        (-46.0692, 3.65, 1.7847),
        (-21.2145, 2.6559, None),
        (-17.1771, 1.6014, 1.7859),
        (421.0666, d24, None),  # 24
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
