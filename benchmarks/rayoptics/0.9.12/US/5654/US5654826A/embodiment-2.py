"""Zoom lens, 19 elements, 81.42 to 196 mm, f/2.88 to 2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d20, d34
    1: (1.92399, 27.22503, 18.32023, 55.999687),
    2: (38.14386, 2.30801, 7.01739, 55.999789),
}


def rows(d5, d15, d20, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (105.5399, 2.8, 1.804581),  # 1
        (73.4058, 11.4, 1.49782),
        (-570.0625, 0.1, None),
        (118.0775, 5.7, 1.49782),
        (1042.072, d5, None),  # 5
        (322.9129, 2.1, 1.748099),
        (122.5766, 3.85, None),
        (-118.7333, 3.5, 1.804581),
        (-61.433, 1.6, 1.56384),
        (262.6262, 19.63071, None),  # 10
        (-119.9235, 1.5, 1.58913),
        (42.1223, 4.5, 1.804581),
        (118.041, 2.4, None),
        (-181.3955, 1.8, 1.796681),
        (139.166, d15, None),  # 15
        (302.278, 3.3, 1.58267),
        (-143.1747, 0.1, None),
        (143.717, 6.9, 1.518601),
        (-49.941, 1.6, 1.804581),
        (-113.3388, d20, None),  # 20
        (35.6047, 4.5856, 1.49782),
        (40.1635, 4.0, None),
        (49.5891, 6.8043, 1.603001),
        (-183.9129, 7.0, None),
        (-91.5083, 2.0, 1.6727),  # 25
        (216.2384, 11.0, None),
        (40.7254, 2.2, 1.595071),
        (30.6237, 2.3696, None),
        (71.2512, 3.0, 1.716999),
        (455.0823, 5.0, None),  # 30
        (-61.3146, 3.2887, 1.804581),
        (-44.3935, 3.1258, None),
        (-29.0066, 3.3761, 1.772789),
        (-44.4133, d34, None),  # 34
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
print(json.dumps(out))
