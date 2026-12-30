"""Camera lens, 9 elements, 59 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d13, d17, d19
    1: (1e10, 10.1333, 1.06, 35.0483, 1.000055),
    2: (147.3272, 15.9676, 11.0755, 57.8583, 1.000158),
    3: (93.2963, 5.4861, 24.1514, 76.6843, 1.000339),
}


def rows(d6, d13, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (47.004, 3.68, 1.757),  # 1
        (0.0, 0.1, None),
        (31.912, 3.75, 1.883),
        (42.82, 1.9, None),
        (172.793, 1.76, 1.6727),  # 5
        (25.94, d6, None),
        (0.0, 4.0, None),
        (-21.741, 1.34, 1.71736),
        (130.087, 4.59, 1.6779),
        (-70.0, 5.1, 1.734),  # 10
        (-32.634, 0.1, None),
        (189.443, 3.27, 1.834),
        (-68.927, d13, None),
        (-147.495, 3.0, 1.883),
        (-47.218, 4.9, None),  # 15
        (-35.745, 1.2, 1.72825),
        (-78.467, d17, None),
        (0.0, 3.0, 1.5168),
        (0.0, d19, None),  # 19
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
print(json.dumps(out))
