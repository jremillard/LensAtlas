"""Zoom lens, 14 elements, 9 to 27 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d6, d9, d27
    1: (0.6, 7.766, 7.471, 1.057527),
    2: (6.374, 3.0, 6.464, 1.057346),
    3: (11.038, 3.5, 1.3, 1.057092),
}


def rows(d4, d6, d9, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (20.5222, 1.5, 1.84666),  # 1
        (14.1866, 0.5, None),
        (15.1032, 6.7, 1.6968),
        (-211.4819, d4, None),
        (542.1463, 0.9, 1.6968),  # 5
        (8.7016, d6, None),
        (-17.426, 0.9, 1.6968),
        (9.3794, 1.8, 1.84666),
        (179.7364, d9, None),
        (0.0, 1.5, None),  # 10
        (14.9978, 2.4, 1.7495),
        (-19.1558, 0.4, None),
        (-10.7133, 1.0, 1.84666),
        (-1239.6132, 1.055, None),
        (800.7773, 1.0, 1.84666),  # 15
        (15.2438, 0.27, None),
        (21.2668, 3.7, 1.7725),
        (-12.2679, 0.15, None),
        (43.6182, 1.9, 1.6968),
        (-52.8744, 4.95, None),  # 20
        (0.0, 9.1, 1.51633),
        (0.0, 5.1, 1.54771),
        (0.0, 0.9, None),
        (0.0, 0.7, 1.51633),
        (0.0, 0.31, None),  # 25
        (0.0, 0.6, 1.48749),
        (0.0, d27, None),  # 27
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
