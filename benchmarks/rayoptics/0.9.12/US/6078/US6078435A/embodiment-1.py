"""Zoom lens, 8 elements, 29 to 77.2 mm, f/4.7 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d16
    1: (36.41, 47.479334),
    2: (10.88, 71.564623),
    3: (2.7, 92.099139),
}


def rows(d8, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (150.747, 3.37, 1.57501),  # 1
        (-1330.318, 0.1, None),
        (71.491, 1.8, 1.8061),
        (19.643, 7.0, None),
        (842.201, 1.6, 1.51633),  # 5
        (32.791, 3.45, None),
        (28.429, 3.46, 1.78472),
        (56.927, d8, None),
        (40.976, 3.5, 1.62299),
        (-72.11, 0.1, None),  # 10
        (19.702, 4.0, 1.53172),
        (92.495, 0.97, None),
        (-95.389, 7.0, 1.71736),
        (18.371, 3.92, None),
        (152.827, 3.5, 1.51633),  # 15
        (-27.405, d16, None),  # 16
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
