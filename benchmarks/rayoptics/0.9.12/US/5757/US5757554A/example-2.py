"""Zoom lens, 26 elements, 5.72 to 45.77 mm, f/1.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29
EPD = 0.29  # no value depends on it

POSITIONS = {  # d8, d10, d13, d18, d25, d28, d48
    1: (4.13, 7.15, 3.74, 0.98, 38.11, 3.76, 3.522708),
    2: (4.13, 7.15, 3.74, 15.46, 21.58, 5.81, 3.512939),
    3: (4.13, 7.15, 3.74, 28.86, 7.05, 6.94, 3.514857),
    4: (4.13, 7.15, 3.74, 33.65, 3.45, 5.75, 3.506203),
    5: (4.13, 7.15, 3.74, 36.35, 2.74, 3.76, 3.503447),
}


def rows(d8, d10, d13, d18, d25, d28, d48):
    """Surfaces 1 to 48: radius (0 is flat), thickness, index."""
    return [
        (130.0, 2.4, 1.77621),  # 1
        (45.16, 18.28, None),
        (226.01, 2.0, 1.60548),
        (72.97, 14.5, None),
        (-163.12, 2.0, 1.62287),  # 5
        (136.14, 0.2, None),
        (87.67, 9.91, 1.76168),
        (526.04, d8, None),
        (-485.31, 11.86, 1.48915),
        (-70.82, d10, None),  # 10
        (1066.75, 11.61, 1.48915),
        (-56.76, 2.2, 1.76168),
        (-127.07, d13, None),
        (90.54, 2.2, 1.83932),
        (51.89, 15.0, 1.49845),  # 15
        (-99.01, 0.2, None),
        (46.95, 7.59, 1.62287),
        (167.42, d18, None),
        (32.57, 1.0, 1.88814),
        (16.77, 4.88, None),  # 20
        (-1035.62, 0.8, 1.80811),
        (55.58, 5.59, None),
        (-16.86, 0.8, 1.77621),
        (63.89, 3.14, 1.93306),
        (-47.18, d25, None),  # 25
        (-26.19, 0.9, 1.77621),
        (29.28, 3.7, 1.81265),
        (-786.13, d28, None),
        (0.0, 2.3, None),
        (-369.12, 3.88, 1.53532),  # 30
        (-34.18, 0.15, None),
        (95.17, 10.11, 1.57392),
        (-22.01, 1.5, 1.88814),
        (-57.56, 14.0, None),
        (63.62, 6.2, 1.50349),  # 35
        (-241.89, 0.15, None),
        (88.5, 6.9, 1.50349),
        (-68.21, 0.15, None),
        (-172.36, 1.75, 1.88814),
        (34.18, 9.4, 1.50229),  # 40
        (-52.47, 0.15, None),
        (-261.12, 1.6, 1.83932),
        (28.1, 8.7, 1.48915),
        (-64.42, 0.15, None),
        (31.76, 5.0, 1.51356),  # 45
        (0.0, 8.27, None),
        (0.0, 55.5, 1.51825),
        (0.0, d48, None),  # 48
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
