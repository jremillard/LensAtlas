"""Zoom lens, 13 elements, 71.4 to 292 mm, f/4.09 to 5.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d13, d19, d23
    1: (2.24237, 4.04337, 51.06705, 24.86161, 40.272003),
    2: (10.6115, 8.38006, 40.6127, 22.61014, 49.450287),
    3: (30.06716, 14.08602, 19.3595, 18.70172, 64.460951),
    4: (58.68274, 12.52721, 2.77583, 8.22863, 82.184729),
    5: (70.04168, 6.79451, 3.38298, 1.99522, 95.475184),
}


def rows(d5, d9, d13, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (224.981, 2.2, 1.80384),  # 1
        (93.5518, 6.8, 1.49782),
        (-530.0147, 0.4, None),
        (92.1085, 5.8, 1.5168),
        (17809.6242, d5, None),  # 5
        (-158.2396, 1.7, 1.79631),
        (48.1972, 2.0, None),
        (36.7162, 4.6, 1.68893),
        (185.3984, d9, None),
        (-58.8727, 1.5, 1.79631),  # 10
        (53.2911, 1.6, None),
        (70.3233, 4.4, 1.69911),
        (-91.1089, d13, None),
        (74.4018, 2.0, 1.804581),
        (39.7363, 6.2, 1.51835),  # 15
        (-72.1866, 0.2, None),
        (50.8262, 6.0, 1.56384),
        (-48.0039, 1.5, 1.80384),
        (-151.9661, d19, None),
        (207.9123, 3.0, 1.69911),  # 20
        (-74.4884, 3.8, None),
        (-69.1994, 1.5, 1.772789),
        (32.9665, d23, None),  # 23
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
