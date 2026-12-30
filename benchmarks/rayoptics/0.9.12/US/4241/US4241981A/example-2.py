"""Zoom lens, 11 elements, 24.7 to 48.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d22
    1: (20.12, 38.55262),
    2: (0.89, 61.310857),
}


def rows(d12, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (228.536, 1.5, 1.883),  # 1
        (41.34, 3.67, None),
        (100.246, 5.52, 1.60342),
        (-85.725, 0.0, None),
        (-85.725, 1.5, 1.816),  # 5
        (-92.3, 0.1, None),
        (34.227, 1.4, 1.83481),
        (16.9, 6.44, None),
        (-144.78, 1.42, 1.618),
        (29.61, 2.74, None),  # 10
        (27.353, 3.49, 1.69895),
        (189.0, d12, None),
        (48.07, 2.28, 1.67),
        (-148.0, 2.4, None),
        (27.832, 1.62, 1.618),  # 15
        (37.63, 0.1, None),
        (19.668, 8.95, 1.58144),
        (-24.213, 0.0, None),
        (-24.213, 2.51, 1.84666),
        (17.35, 1.92, None),  # 20
        (2444.907, 2.17, 1.72151),
        (-23.37, d22, None),  # 22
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
