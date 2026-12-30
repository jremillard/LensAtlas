"""Zoom lens, 12 elements, 76 to 146 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d10, d13, d22
    1: (1e10, 2.202, 24.862, 8.787, 48.18337),
    2: (3755.0, 5.621, 24.862, 8.787, 48.18335),
    3: (1e10, 30.288, 0.603, 4.959, 48.18411),
    4: (7502.5, 31.974, 0.603, 4.959, 48.18412),
}


def rows(d5, d10, d13, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (114.4266, 6.5, 1.62041),  # 1
        (-114.0061, 2.5, 1.80518),
        (-503.991, 0.2, None),
        (143.0552, 4.0, 1.48749),
        (-1820.1154, d5, None),  # 5
        (-131.4978, 4.0, 1.80518),
        (-45.0313, 1.7, 1.48749),
        (55.4949, 4.0, None),
        (-44.459, 1.4, 1.56873),
        (145.6729, d10, None),  # 10
        (156.1381, 6.5, 1.5725),
        (-26.4575, 2.0, 1.71736),
        (-61.9129, d13, None),
        (0.0, 1.5, None),
        (25.2207, 5.9, 1.48749),  # 15
        (4203.7771, 1.5512, None),
        (-626.0682, 2.1369, 1.834),
        (135.8456, 21.1918, None),
        (77.2753, 3.2, 1.65016),
        (-149.1128, 5.0, None),  # 20
        (-20.9916, 1.9866, 1.7725),
        (-45.9368, d22, None),  # 22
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
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_4"] = magnification(lens)
print(json.dumps(out))
