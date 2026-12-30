"""Zoom lens, 11 elements, 72 to 195.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d20
    1: (1.5, 41.0, 37.65458),
    2: (25.84, 21.49, 37.67932),
    3: (34.46, 2.55, 37.88072),
}


def rows(d5, d10, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (100.61, 6.5, 1.5),  # 1
        (-208.0, 0.2, None),
        (108.1, 8.1, 1.534),
        (-130.0, 3.5, 1.797),
        (965.06, d5, None),  # 5
        (-608.86, 2.3, 1.794),
        (21.02, 5.1, 1.847),
        (47.4, 3.81, None),
        (-61.93, 2.0, 1.815),
        (-717.67, d10, None),  # 10
        (58.55, 3.7, 1.742),
        (-206.21, 0.2, None),
        (27.13, 6.8, 1.487),
        (-73.05, 0.59, None),
        (-74.44, 3.0, 1.805),  # 15
        (83.46, 36.59, None),
        (-16.48, 2.0, 1.843),
        (-31.29, 0.2, None),
        (144.41, 3.4, 1.796),
        (-79.57, d20, None),  # 20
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
