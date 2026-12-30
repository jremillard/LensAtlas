"""Zoom lens, 13 elements, 38.805 to 134.372 mm, f/4 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d14, d18, d23
    1: (2.2273, 10.8513, 3.7674, 7.5349, 16.14405),
    2: (8.041, 4.6265, 6.5729, 4.7295, 35.00037),
    3: (16.1664, 1.2558, 8.7907, 2.5116, 59.21143),
}


def rows(d3, d9, d14, d18, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (102.3695, 1.38, 1.86074),  # 1
        (45.787, 4.4, 1.5186),
        (-60.9915, d3, None),
        (-43.7761, 1.26, 1.80411),
        (19.8936, 0.88, None),  # 5
        (20.8266, 2.76, 1.78472),
        (-242.4147, 1.13, None),
        (-27.4354, 1.26, 1.7481),
        (-166.9688, d9, None),
        (46.891, 1.88, 1.58913),  # 10
        (-69.748, 0.13, None),
        (20.6174, 2.51, 1.58913),
        (-59.5192, 1.26, 1.79504),
        (436.9679, d14, None),
        (0.0, 1.88, None),  # 15
        (53.8202, 2.51, 1.51835),
        (-16.8025, 1.26, 1.80518),
        (-44.6622, d18, None),
        (-83.6953, 2.89, 1.80518),
        (-18.0993, 1.26, 1.84042),  # 20
        (-81.1007, 4.63, None),
        (-11.1111, 1.51, 1.77279),
        (-24.8181, d23, None),  # 23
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
