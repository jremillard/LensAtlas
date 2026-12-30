"""Zoom lens, 17 elements, 82 to 390 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d18, d20, d25, d28
    1: (7.42382, 28.17593, 4.1217, 37.61504, 26.90151, 41.256673),
    2: (42.78673, 16.35257, 15.94507, 28.65559, 16.53637, 60.581432),
    3: (59.35655, 5.00406, 27.29358, 32.2222, 1.46427, 72.087272),
}


def rows(d5, d13, d18, d20, d25, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (126.7716, 3.7, 1.805182),  # 1
        (79.9886, 11.0, 1.49782),
        (-2055.6763, 0.2, None),
        (117.9785, 7.3, 1.49782),
        (-906.2409, d5, None),  # 5
        (-15577.166, 3.9, 1.805182),
        (-57.2071, 1.8, 1.79631),
        (168.8912, 4.5736, None),
        (-95.0141, 1.7, 1.64),
        (32.045, 4.1, 1.80384),  # 10
        (74.4412, 4.9512, None),
        (-115.6889, 2.0, 1.796681),
        (79135.948, d13, None),
        (62.8733, 4.7, 1.48749),
        (-182.4992, 0.2, None),  # 15
        (80.697, 5.5, 1.48749),
        (-56.1366, 2.0, 1.79631),
        (-117.6956, d18, None),
        (-62.7055, 1.5, 1.5168),
        (1147.714, d20, None),  # 20
        (134.394, 5.4, 1.48749),
        (-30.0602, 2.0, 1.805182),
        (-50.0206, 0.2, None),
        (53.5997, 3.5, 1.5168),
        (-602.0424, d25, None),  # 25
        (-75.0368, 1.5, 1.796681),
        (25.843, 4.0, 1.805182),
        (76.4832, d28, None),  # 28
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
