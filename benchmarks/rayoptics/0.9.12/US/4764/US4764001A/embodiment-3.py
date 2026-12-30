"""Endoscope objective, 6 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.044  # no value depends on it

POSITIONS = {  # object distance, d5, d10, d12
    1: (14.20454, 0.7101, 0.2274, -0.082177),
    2: (1.53409, 0.1708, 0.7667, -0.082153),
}


def rows(d5, d10, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (3.6957, 0.1989, 1.51633),  # 1
        (0.3701, 0.4676, None),
        (0.0, 0.1272, None),
        (-1.4476, 0.3888, 1.51633),
        (-0.6918, d5, None),  # 5
        (3.2891, 0.6936, 1.51633),
        (-2.0554, 0.4029, None),
        (1.5486, 1.2372, 1.51633),
        (-1.0511, 0.3899, 1.84666),
        (19.7115, d10, None),  # 10
        (3.7001, 0.6818, 1.51633),
        (0.0, d12, None),  # 12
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
