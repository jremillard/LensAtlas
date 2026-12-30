"""Fisheye projection lens with an image inside, 23 elements, 8.65 mm, f/2.5 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.43  # no value depends on it

POSITIONS = {  # d14, d18, d49
    1: (5.5372, 7.381, 9.23513),
    2: (5.5531, 7.3651, 9.2535),
    3: (5.5399, 7.3783, 9.22719),
}


def rows(d14, d18, d49):
    """Surfaces 1 to 49: radius (0 is flat), thickness, index."""
    return [
        (59.7062, 3.5, 1.90366),  # 1
        (33.7378, 9.6034, None),
        (52.2947, 2.5, 1.83481),
        (21.8876, 10.22, None),
        (243.4931, 2.0, 1.62041),  # 5
        (18.9943, 4.4709, None),
        (24.6612, 11.3876, 1.48749),
        (-66.7739, 3.8696, None),
        (-55.2096, 15.0, 1.72916),
        (-14.4201, 0.2, None),  # 10
        (-14.9029, 2.0, 1.80809),
        (164.2293, 2.4327, None),
        (-510.0038, 7.8762, 1.59349),
        (-24.3173, d14, None),
        (65.3714, 13.6134, 1.48749),  # 15
        (-56.3912, 12.8749, None),
        (-44.6612, 3.0, 1.64769),
        (99.3668, d18, None),
        (-856.7907, 12.1784, 1.80809),
        (-55.4672, 0.2, None),  # 20
        (343.6918, 9.3937, 1.80518),
        (-119.8962, 0.2, None),
        (52.9805, 14.4854, 1.80809),
        (87.9351, 35.6302, None),
        (-395.0787, 7.2075, 1.48749),  # 25
        (-43.9387, 1.5136, None),
        (-42.7977, 2.0, 1.72825),
        (46.8564, 72.4753, None),
        (-771.1134, 8.6281, 1.72916),
        (-77.6615, 95.5766, None),  # 30
        (161.1551, 4.9172, 1.84666),
        (-240.6117, 1.2698, None),
        (-143.9505, 2.0, 1.59349),
        (1171.8634, 41.6089, None),
        (0.0, 60.2999, None),  # 35
        (165.0868, 2.0, 1.8061),
        (66.6496, 4.1223, None),
        (150.8431, 8.8197, 1.55032),
        (-47.5194, 0.7129, None),
        (-49.8207, 2.0, 1.80518),  # 40
        (239.6285, 0.2, None),
        (118.6456, 10.8968, 1.55032),
        (-47.8969, 0.7987, None),
        (-46.0148, 2.5, 1.80518),
        (-68.9021, 0.2, None),  # 45
        (84.3392, 6.498, 1.72916),
        (-1209.1925, 10.0, None),
        (0.0, 95.0, 1.5168),
        (0.0, d49, None),  # 49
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
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))
