"""Zoom lens, 14 elements, 51.64 to 108.43 mm, f/3.65 to 4.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d21, d24
    1: (49.4355, 3.2331, 60.031199),
    2: (2.9686, 42.9946, 70.050345),
}


def rows(d9, d21, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (62.3438, 3.0, 1.805),  # 1
        (37.4335, 9.0505, None),
        (88.0061, 3.0, 1.805),
        (42.8985, 11.1813, None),
        (-181.71, 3.0, 1.6512),  # 5
        (132.9246, 3.7732, 1.80501),
        (814.1023, 0.1, None),
        (55.1859, 5.1352, 1.80501),
        (104.8636, d9, None),
        (116.1086, 4.9631, 1.497),  # 10
        (-77.1436, 0.1, None),
        (37.2374, 8.6316, 1.75952),
        (-59.0895, 10.489, 1.80503),
        (20.1183, 5.6893, 1.497),
        (172.8369, 2.7, None),  # 15
        (0.0, 2.0, None),
        (-120.7023, 3.6913, 1.51103),
        (-26.4439, 11.9011, 1.64942),
        (63.7744, 1.1515, None),
        (-62425.7755, 3.121, 1.805),  # 20
        (-44.5881, d21, None),
        (-33.4901, 1.9999, 1.58329),
        (-62.3615, 5.3682, 1.71611),
        (-35.9284, d24, None),  # 24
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
