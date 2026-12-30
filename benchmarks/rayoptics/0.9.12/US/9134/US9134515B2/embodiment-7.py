"""Telephoto lens, 16 elements, 135 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d16, d18, d19, d21, d26
    1: (1e10, 3.44, 29.99, 0.99, 1.3, 20.91, 25.09),
    2: (331.59, 18.57, 14.85, 0.99, 1.3, 10.15, 35.84),
    3: (202.69, 32.43, 1.0, 0.99, 1.3, 0.99, 45.0),
}


def rows(d11, d16, d18, d19, d21, d26):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (211.789, 7.87, 1.48749),  # 1
        (-69.054, 3.69, None),
        (-59.507, 1.8, 1.801),
        (268.607, 1.0, None),
        (118.029, 7.52, 1.497),  # 5
        (-81.79, 0.49, None),
        (108.264, 3.82, 1.71736),
        (36766.973, 0.5, None),
        (56.536, 1.65, 1.834),
        (34.096, 8.77, 1.48749),  # 10
        (609.617, d11, None),
        (-223.964, 1.49, 1.7725),
        (58.252, 4.87, None),
        (-117.38, 2.2, 1.6516),
        (57.743, 4.84, 1.84666),  # 15
        (-1008.969, d16, None),
        (-973.22, 2.74, 1.63854),
        (-112.404, d18, None),
        (0.0, d19, None),
        (-602.59, 1.49, 1.53172),  # 20
        (180.195, d21, None),
        (46.644, 6.25, 1.72916),
        (-260.864, 0.27, None),
        (46.599, 7.76, 1.497),
        (-49.232, 1.65, 1.56732),  # 25
        (24.734, d26, None),
        (-37.691, 1.6, 1.60342),
        (-71.648, 0.25, None),
        (41.962, 3.09, 1.72916),
        (56.928, 46.35, None),  # 30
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
