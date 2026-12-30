"""Camera lens, 15 elements, 219.988 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d16, d17, d22, d28
    1: (8.93482, 48.67817, 38.99927, 9.8706, 58.6015),
    2: (32.30173, 25.31126, 18.58195, 30.28791, 58.51021),
    3: (53.30294, 4.31005, 3.58851, 45.28135, 57.65735),
}


def rows(d11, d16, d17, d22, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (258.3171, 15.0, 1.729157),  # 1
        (-463.5027, 0.3, None),
        (118.397, 16.0, 1.59319),
        (911.5383, 3.8, None),
        (-639.7392, 3.8506, 1.85026),  # 5
        (223.5223, 9.1199, None),
        (125.4664, 12.8, 1.456),
        (-684.1438, 0.1594, None),
        (92.1119, 3.8506, 1.788001),
        (49.913, 14.5, 1.49782),  # 10
        (210.979, d11, None),
        (-4316.8254, 3.0805, 1.696797),
        (81.5657, 5.6, None),
        (-477.8628, 2.9704, 1.696797),
        (45.3786, 7.5, 1.84666),  # 15
        (85.1484, d16, None),
        (0.0, d17, None),
        (146.105, 6.5, 1.49782),
        (-134.0472, 0.3, None),
        (96.7435, 12.0, 1.603001),  # 20
        (-60.575, 1.9803, 1.7495),
        (-183.0858, d22, None),
        (-118.1879, 2.2003, 1.69895),
        (50.6161, 10.7983, None),
        (84.1488, 11.5, 1.7495),  # 25
        (-60.1396, 0.11, None),
        (-71.7556, 2.2003, 1.48749),
        (444.5196, d28, None),  # 28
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
print(json.dumps(out))
