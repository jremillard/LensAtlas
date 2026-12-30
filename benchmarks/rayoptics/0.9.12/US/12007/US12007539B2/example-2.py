"""Projection zoom lens, 16 elements, 105.656 to 162.89 mm, f/2.501 to 2.512. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d33
    1: (4.03, 37.267, 18.199),
    2: (12.833, 25.577, 21.086),
    3: (32.371, 3.126, 23.999),
}


def rows(d6, d16, d33):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (343.326, 2.9, 1.5927),  # 1
        (104.407, 3.826, None),
        (223.282, 4.777, 1.497),
        (24532.389, 0.2, None),
        (92.876, 9.797, 1.497),  # 5
        (-620.634, d6, None),
        (96.948, 10.521, 1.5927),
        (1004.855, 16.386, None),
        (896.379, 2.0, 1.48749),
        (58.337, 5.368, None),  # 10
        (-124.437, 2.0, 1.48749),
        (51.137, 6.455, None),
        (-81.968, 2.0, 1.48749),
        (646.363, 1.05, None),
        (88.685, 3.842, 1.62041),  # 15
        (349.302, d16, None),
        (0.0, 12.22, None),
        (260.012, 15.0, 1.59282),
        (-117.028, 1.687, None),
        (-80.318, 2.2, 1.673),  # 20
        (-140.353, 25.798, None),
        (55.081, 12.252, 1.497),
        (-210.792, 11.499, None),
        (-210.629, 2.2, 1.717),
        (65.081, 2.739, None),  # 25
        (116.664, 14.972, 1.59282),
        (-98.585, 13.341, None),
        (-44.32, 2.2, 1.5168),
        (67.8, 1.191, None),
        (74.079, 14.081, 1.497),  # 30
        (-68.602, 6.817, None),
        (97.392, 11.549, 1.59282),
        (-882.068, d33, None),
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
