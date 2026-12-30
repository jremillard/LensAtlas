"""Zoom lens, 12 elements, 131.5 to 51 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d13, d22
    1: (33.96, 3.32, 2.5, 43.684887),
    2: (0.96, 28.44, 10.38, 43.674685),
}


def rows(d5, d11, d13, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (86.17, 3.6, 1.6583),  # 1
        (185.22, 0.1, None),
        (67.81, 1.7, 1.8052),
        (43.23, 7.6, 1.6228),
        (396.8, d5, None),  # 5
        (-864.3, 1.3, 1.6935),
        (22.17, 4.6, None),
        (-314.4, 1.2, 1.6583),
        (62.677, 0.5, None),
        (32.08, 3.05, 1.8052),  # 10
        (113.28, d11, None),
        (-42.35, 1.2, 1.6204),
        (-133.24, d13, None),
        (86.97, 4.5, 1.5168),
        (-44.32, 0.1, None),  # 15
        (34.11, 6.5, 1.5168),
        (-40.16, 2.0, 1.8074),
        (679.8, 26.5, None),
        (293.2, 4.0, 1.6204),
        (-45.88, 6.96, None),  # 20
        (-23.67, 2.0, 1.671),
        (-55.19, d22, None),  # 22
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
