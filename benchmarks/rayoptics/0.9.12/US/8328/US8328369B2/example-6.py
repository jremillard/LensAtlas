"""Projection zoom lens, 15 elements, 1 to 1.33 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d13, d16, d19, d26, d31
    1: (0.659, 0.241, 1.432, 0.655, 0.012, 0.002412458),
    2: (0.603, 0.469, 1.059, 0.705, 0.163, 0.0005911187),
    3: (0.538, 0.972, 0.252, 0.75, 0.486, -0.006254349),
}


def rows(d8, d13, d16, d19, d26, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (3.904, 0.583, 1.6968),  # 1
        (16.513, 0.008, None),
        (2.955, 0.132, 1.713),
        (1.526, 0.492, None),
        (6.609, 0.109, 1.713),  # 5
        (1.772, 0.562, None),
        (-2.502, 0.089, 1.744),
        (2.619, d8, None),
        (5.262, 0.111, 1.8052),
        (2.425, 0.809, 1.7725),  # 10
        (-2.702, 0.008, None),
        (2.781, 0.274, 1.67),
        (11.994, d13, None),
        (5.712, 0.373, 1.62),
        (-2.253, 0.078, 1.804),  # 15
        (3.101, d16, None),
        (0.0, 0.213, None),
        (2.555, 0.141, 1.67),
        (-6.635, d19, None),
        (1.682, 0.054, 1.6477),  # 20
        (1.196, 0.268, None),
        (-0.981, 0.062, 1.7174),
        (3.474, 0.346, 1.497),
        (-1.345, 0.008, None),
        (5.938, 0.364, 1.497),  # 25
        (-1.789, d26, None),
        (3.149, 0.268, 1.7859),
        (-13.663, 0.763, None),
        (0.0, 1.215, 1.5163),
        (0.0, 0.116, 1.4875),  # 30
        (0.0, d31, None),  # 31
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
