"""Zoom projection lens, 7 elements, 23.5 to 44.8 mm, f/7 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d16
    1: (1.5, 24.4, -0.002791569),
    2: (6.3, 17.0, 0.08547752),
    3: (14.1, 11.2, -0.03593577),
}


def rows(d4, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-89.39, 1.0, 1.7856),  # 1
        (13.24, 1.0, None),
        (14.63, 2.0, 1.6733),
        (71.38, d4, None),
        (29.2, 2.2, 1.7883),  # 5
        (-71.67, 0.2, None),
        (10.02, 2.5, 1.6935),
        (41.18, 0.5, None),
        (-216.83, 2.0, 1.8051),
        (8.77, 2.0, None),  # 10
        (33.14, 5.0, 1.5656),
        (-14.79, 8.0, None),
        (-24.47, 1.4, 1.618),
        (87.91, d14, None),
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
