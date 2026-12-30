"""Zoom lens, 19 elements, 81.6 to 392 mm, f/4.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15, d20, d24, d32
    1: (5.0373, 81.4597, 15.7565, 20.3376, 64.993995),
    2: (26.0405, 37.7472, 34.4194, 6.4059, 82.864761),
    3: (34.5903, 2.0, 30.5155, 2.0, 117.959909),
}


def rows(d8, d15, d20, d24, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (88.8502, 3.3, 1.79952),  # 1
        (65.7614, 10.3, 1.49782),
        (461.9657, 0.1, None),
        (219.2034, 5.0, 1.49782),
        (-682.7306, 0.1, None),  # 5
        (100.7146, 3.0, 1.84666),
        (72.6863, 6.3, 1.59319),
        (223.1238, d8, None),
        (454.6325, 2.0, 1.7725),
        (62.1215, 4.4, None),  # 10
        (-116.1137, 2.0, 1.755),
        (54.3078, 5.3, 1.80809),
        (-199.2381, 1.9, None),
        (-68.8551, 2.0, 1.816),
        (4047.5114, d15, None),  # 15
        (265.93, 4.7, 1.72),
        (-98.1908, 0.2, None),
        (496.8226, 7.0, 1.603),
        (-68.7179, 2.0, 1.84666),
        (-256.9321, d20, None),  # 20
        (-97.1763, 2.0, 1.834),
        (-66.4692, 1.8, 1.7725),
        (-236.7733, 3.0, None),
        (0.0, d24, None),
        (33.0102, 4.0, 1.804),  # 25
        (66.4615, 15.4, None),
        (89.2303, 1.3, 1.68893),
        (18.9449, 14.0, 1.48749),
        (-52.5904, 5.2, None),
        (-30.836, 1.5, 1.816),  # 30
        (36.0629, 4.7, 1.80518),
        (-97.4474, d32, None),  # 32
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
