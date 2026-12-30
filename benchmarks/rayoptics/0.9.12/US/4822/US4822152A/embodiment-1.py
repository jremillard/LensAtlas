"""Zoom lens, 12 elements, 39.03 to 84 mm, f/4.5 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d19, d23
    1: (1.55, 6.817, 15.018, 9.940326),
    2: (6.568, 5.252, 8.553, 23.438563),
    3: (13.44, 3.306, 3.116, 39.109975),
}


def rows(d5, d10, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (1000.0, 1.5, 1.84666),  # 1
        (54.037, 3.5, 1.6968),
        (685.901, 0.15, None),
        (30.109, 3.6, 1.51741),
        (-735.755, d5, None),  # 5
        (-49.662, 1.219, 1.7725),
        (19.014, 3.001, 1.80518),
        (94.078, 1.292, None),
        (-26.594, 1.18, 1.72916),
        (-46.031, d10, None),  # 10
        (0.0, 2.0, None),
        (39.181, 1.708, 1.67607),
        (-46.68, 0.15, None),
        (23.666, 2.521, 1.58144),
        (-30.712, 0.941, None),  # 15
        (-21.719, 1.603, 1.80518),
        (24.143, 2.484, None),
        (45.176, 3.266, 1.56732),
        (-21.874, d19, None),
        (-26.797, 2.72, 1.68893),  # 20
        (-16.928, 3.0, None),
        (-15.303, 1.295, 1.7725),
        (-510.056, d23, None),  # 23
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
