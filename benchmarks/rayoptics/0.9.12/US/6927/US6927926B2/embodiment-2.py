"""Telephoto lens, 12 elements, 300.008 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d13, d16, d22
    1: (1e10, 63.4474, 19.326, 10.6109, 98.362566),
    2: (3000.3984, 78.366, 4.4074, 15.9866, 92.94421),
}


def rows(d8, d13, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (239.9233, 5.0, 1.68893),  # 1
        (148.0, 0.5, None),
        (151.0206, 17.0, 1.497),
        (-393.6157, 1.372, None),
        (146.3294, 15.5935, 1.497),  # 5
        (2465.3142, 3.2396, None),
        (-713.5453, 7.4334, 1.834),
        (1542.0242, d8, None),
        (-1031.4823, 10.0, 1.84666),
        (-131.5347, 3.7482, 1.6134),  # 10
        (-400.7926, 6.0783, None),
        (-183.5263, 4.1985, 1.6968),
        (99.6614, d13, None),
        (76.1516, 4.5846, 1.68893),
        (55.3835, 12.0, 1.497),  # 15
        (-118.0251, d16, None),
        (0.0, 5.2721, None),
        (-86.2238, 5.0, 1.56732),
        (117.8769, 5.0, 1.8061),
        (-169.0002, 5.0, None),  # 20
        (63.754, 5.0, 1.6968),
        (40.9137, d22, None),  # 22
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
