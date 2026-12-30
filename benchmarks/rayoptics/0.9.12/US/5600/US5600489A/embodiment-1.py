"""Zoom lens, 6 elements, 209.9 to 185.5 mm, f/6 to 5.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d11, d13
    1: (1.474, 2.502, 390.641),
    2: (19.607, 8.147, 252.4426),
    3: (6.8, 21.0, 506.2379),
}


def rows(d2, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-123.71, 3.6, 1.5407),  # 1
        (-466.47, d2, None),
        (53.3, 5.5, 1.713),
        (95.59, 0.3, None),
        (55.0, 5.0, 1.713),  # 5
        (100.0, 3.7, None),
        (488.47, 3.0, 1.5927),
        (37.89, 9.6, None),
        (85.55, 5.8, 1.7495),
        (-208.79, 0.0, None),  # 10
        (0.0, d11, None),
        (264.94, 3.5, 1.5174),
        (96.22, d13, None),  # 13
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
