"""Zoom lens, 18 elements, 95 to 226.6 mm, f/4.68 to 4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d14, d31
    1: (1.6, 61.4, 11.8, 50.782821),
    2: (46.7, 2.5, 25.7, 50.715973),
    3: (68.9, 3.4, 2.7, 50.607132),
}


def rows(d5, d11, d14, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (134.56, 1.8, 1.80518),  # 1
        (101.277, 7.0, 1.49782),
        (546.812, 1.0, None),
        (77.194, 4.0, 1.49782),
        (124.044, d5, None),  # 5
        (40.981, 5.0, 1.78472),
        (59.996, 1.5, 1.883),
        (36.961, 6.7, None),
        (-131.117, 3.4, 1.80518),
        (-53.784, 1.5, 1.883),  # 10
        (197.416, d11, None),
        (-172.226, 3.0, 1.7552),
        (-80.0, 2.0, 1.72),
        (-364.448, d14, None),
        (0.0, 3.0, None),  # 15
        (-636.174, 4.0, 1.49782),
        (-57.515, 0.3, None),
        (84.998, 6.0, 1.48749),
        (-47.705, 2.0, 1.7495),
        (-289.998, 25.9, None),  # 20
        (70.499, 4.6, 1.49782),
        (-117.909, 25.9, None),
        (-188.78, 3.5, 1.72825),
        (-111.267, 1.5, 1.788),
        (46.602, 5.0, None),  # 25
        (-119.084, 2.0, 1.51823),
        (-220.0, 5.0, None),
        (-30.419, 3.0, 1.5168),
        (-48.713, 0.2, None),
        (228.879, 5.0, 1.744),  # 30
        (-64.531, d31, None),  # 31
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
