"""Zoom projection lens, 7 elements, 23.4 to 44.8 mm, f/7 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d16
    1: (1.5, 27.5, -0.006205939),
    2: (7.1, 19.8, -0.01744846),
    3: (16.1, 13.6, -0.004867207),
}


def rows(d4, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-62.87, 1.0, 1.7856),  # 1
        (14.46, 1.0, None),
        (15.52, 2.0, 1.6734),
        (98.94, d4, None),
        (40.76, 2.2, 1.7883),  # 5
        (-75.79, 0.2, None),
        (10.26, 2.5, 1.6935),
        (41.1, 0.5, None),
        (-116.12, 2.0, 1.8052),
        (9.95, 2.0, None),  # 10
        (22.85, 5.0, 1.5657),
        (-16.6, 8.0, None),
        (-12.6, 1.4, 1.618),
        (-29.8, d14, None),
        (0.0, 3.0, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
