"""Zoom lens, 12 elements, 9.75 to 28 mm, f/0.97 to 1.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.49  # no value depends on it

POSITIONS = {  # d5, d11, d22
    1: (29.565, 1.9, 1.010063),
    2: (14.978, 9.975, 1.009911),
    3: (2.4, 29.969, 1.009962),
}


def rows(d5, d11, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (202.38, 1.2, 1.7725),  # 1
        (65.702, 1.5, None),
        (-78.718, 1.2, 1.7725),
        (19.681, 2.9, 1.84666),
        (54.748, d5, None),  # 5
        (108.147, 1.2, 1.84666),
        (37.029, 4.0, 1.7725),
        (-48.325, 0.1, None),
        (37.917, 3.9, 1.7725),
        (-44.297, 1.2, 1.84666),  # 10
        (0.0, d11, None),
        (0.0, 1.5, None),
        (10.928, 5.0, 1.7725),
        (11.596, 2.9, None),
        (-29.259, 1.6, 1.7569),  # 15
        (10.561, 2.1, None),
        (-174.001, 2.2, 1.7725),
        (-15.827, 0.1, None),
        (14.911, 3.35, 1.7725),
        (-32.146, 2.72, None),  # 20
        (0.0, 4.9, 1.53996),
        (0.0, d22, None),  # 22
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
