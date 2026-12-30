"""Zoom lens, 18 elements, 72.05 to 174.6 mm, f/4.45 to 5.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d17, d22, d33
    1: (2.7, 43.91, 50.619568),
    2: (10.73027, 26.44398, 60.054995),
    3: (20.52761, 2.65425, 74.047165),
}


def rows(d17, d22, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (89.0624, 2.5, 1.7847),  # 1
        (44.3511, 3.6, None),
        (78.0116, 8.2, 1.80458),
        (-138.0643, 0.1, None),
        (206.1362, 1.8, 1.64),  # 5
        (43.1948, 10.1, None),
        (-49.195, 1.8, 1.80384),
        (-267.1119, 0.1, None),
        (80.6103, 3.7, 1.74),
        (246.9456, 2.63, None),  # 10
        (84.8796, 4.5, 1.77278),
        (-280.3481, 0.1, None),
        (101.6075, 1.8, 1.74),
        (34.993, 7.6, 1.49782),
        (-238.623, 0.1, None),  # 15
        (72.6182, 3.5, 1.64),
        (185.8599, d17, None),
        (-1893.6103, 1.4, 1.77278),
        (30.249, 3.9, 1.80458),
        (99.9829, 1.8, None),  # 20
        (-89.5, 1.4, 1.6968),
        (89.5, d22, None),
        (0.0, 1.0, None),
        (147.69, 3.2, 1.64),
        (-67.3328, 0.1, None),  # 25
        (29.1657, 7.1, 1.48749),
        (-38.135, 1.4, 1.80384),
        (38.135, 3.1, 1.48749),
        (127.1342, 15.6, None),
        (411.4923, 3.7, 1.74),  # 30
        (-40.2846, 15.65, None),
        (-24.4631, 1.4, 1.79668),
        (-102.6504, d33, None),  # 33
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
