"""Zoom lens, 12 elements, 8.68 to 27.19 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.43  # no value depends on it

POSITIONS = {  # d5, d10, d21, d23, d25
    1: (0.5, 14.68, 4.85, 2.5, 9.451149),
    2: (11.75, 3.42, 6.12, 1.23, 9.451888),
}


def rows(d5, d10, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (51.23, 1.3, 1.80518),  # 1
        (27.35, 5.5, 1.62299),
        (-861.72, 0.15, None),
        (22.68, 4.1, 1.6968),
        (84.5, d5, None),  # 5
        (21.79, 0.7, 1.7859),
        (7.72, 2.7, None),
        (-13.76, 0.6, 1.70154),
        (9.63, 2.9, 1.84666),
        (-167.82, d10, None),  # 10
        (-5.79, 0.65, 1.5927),
        (-9.55, 0.15, None),
        (-15.85, 1.8, 1.60311),
        (-10.38, 1.0, None),
        (0.0, 1.5, None),  # 15
        (92.29, 2.7, 1.6223),
        (-20.46, 0.15, None),
        (14.68, 2.7, 1.51742),
        (-170.76, 0.68, None),
        (17.06, 0.7, 1.84666),  # 20
        (7.69, d21, None),
        (12.3, 2.7, 1.48749),
        (-19.16, d23, None),
        (0.0, 5.5, 1.51633),
        (0.0, d25, None),  # 25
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
