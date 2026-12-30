"""Zoom lens, 18 elements, 81.6 to 392 mm, f/4.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d18, d22, d30
    1: (4.9581, 80.4033, 15.8892, 21.3886, 66.550689),
    2: (26.3218, 37.3598, 34.3003, 7.0919, 84.165759),
    3: (34.9568, 2.0, 30.3362, 2.0, 120.054723),
}


def rows(d6, d13, d18, d22, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (88.3109, 3.3, 1.79952),  # 1
        (64.9396, 13.3, 1.49782),
        (-396.6101, 0.1, None),
        (91.4065, 3.0, 1.84666),
        (67.3855, 6.9, 1.59319),  # 5
        (226.2386, d6, None),
        (289.4312, 2.0, 1.7725),
        (59.5668, 4.4, None),
        (-109.2759, 2.0, 1.755),
        (53.9405, 5.4, 1.80809),  # 10
        (-193.3459, 1.9, None),
        (-68.172, 2.0, 1.816),
        (3004.7073, d13, None),
        (272.5667, 4.7, 1.72),
        (-97.9868, 0.2, None),  # 15
        (349.435, 7.0, 1.603),
        (-70.7966, 2.0, 1.84666),
        (-296.8721, d18, None),
        (-100.973, 2.0, 1.834),
        (-66.4844, 1.8, 1.7725),  # 20
        (-319.2856, 3.0, None),
        (0.0, d22, None),
        (33.4163, 4.0, 1.804),
        (69.6041, 15.3, None),
        (87.7229, 1.3, 1.68893),  # 25
        (19.0435, 14.0, 1.48749),
        (-54.4058, 5.3, None),
        (-31.0254, 1.5, 1.816),
        (37.8341, 4.5, 1.80518),
        (-92.5488, d30, None),  # 30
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
