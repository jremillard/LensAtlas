"""Projection zoom lens, 16 elements, 86.563 to 143.771 mm, f/2.498 to 2.512. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d33
    1: (2.0, 43.888, 20.426),
    2: (24.86, 15.395, 26.06),
    3: (36.609, 2.549, 27.157),
}


def rows(d6, d16, d33):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (276.904, 2.9, 1.5927),  # 1
        (100.265, 4.039, None),
        (220.471, 4.496, 1.497),
        (1896.404, 0.2, None),
        (90.627, 9.778, 1.497),  # 5
        (-688.185, d6, None),
        (95.825, 6.4, 1.5927),
        (1719.42, 14.879, None),
        (994.923, 2.0, 1.48749),
        (56.692, 4.753, None),  # 10
        (-117.05, 2.0, 1.48749),
        (54.436, 5.268, None),
        (-81.01, 2.0, 1.48749),
        (408.826, 4.449, None),
        (107.458, 6.741, 1.618),  # 15
        (4116.797, d16, None),
        (0.0, 13.647, None),
        (184.893, 11.0, 1.59282),
        (-162.609, 2.087, None),
        (-83.078, 2.2, 1.673),  # 20
        (-139.302, 29.616, None),
        (56.238, 11.133, 1.497),
        (-193.121, 11.203, None),
        (-277.929, 2.2, 1.7433),
        (64.25, 3.068, None),  # 25
        (128.551, 7.638, 1.59282),
        (-101.362, 13.213, None),
        (-44.273, 2.2, 1.51823),
        (73.02, 1.996, None),
        (85.36, 13.792, 1.497),  # 30
        (-66.051, 0.2, None),
        (90.527, 9.276, 1.59282),
        (-897.559, d33, None),
        (0.0, 95.0, 1.5168),
        (0.0, 3.0, None),  # 35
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
