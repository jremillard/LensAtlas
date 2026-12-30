"""Zoom lens, 11 elements, 29.019 to 86.513 mm, f/3.7 to 10.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d20
    1: (2.89, 9.07, 8.48279),
    2: (8.63, 1.57, 56.380263),
}


def rows(d4, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-29.22, 1.15, 1.84666),  # 1
        (-63.28, 0.1, None),
        (173.961, 3.4, 1.58913),
        (-26.734, d4, None),
        (-15.939, 0.85, 1.8042),  # 5
        (9.301, 3.08, 1.72825),
        (-56.868, 0.37, None),
        (21.385, 3.86, 1.51823),
        (-7.731, 6.1, 1.7859),
        (-12.206, 0.1, None),  # 10
        (32.85, 2.8, 1.5168),
        (-11.482, 0.8, 1.84666),
        (-34.5, 1.2, None),
        (0.0, d14, None),
        (-82.495, 2.9, 1.80518),  # 15
        (-16.65, 0.1, None),
        (-22.913, 1.0, 1.62299),
        (62.21, 3.89, None),
        (-10.996, 1.2, 1.757),
        (-89.15, d20, None),  # 20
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
print(json.dumps(out))
