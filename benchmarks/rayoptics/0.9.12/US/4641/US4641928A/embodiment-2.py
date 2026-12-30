"""Zoom lens, 14 elements, 102 to 294.784 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d14, d24
    1: (1.211, 37.463, 23.112, 67.041979),
    2: (53.511, 1.061, 7.214, 67.043524),
}


def rows(d5, d11, d14, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (249.101, 2.0, 1.71736),  # 1
        (90.1, 7.5, 1.48749),
        (-279.981, 0.2, None),
        (83.989, 6.5, 1.48749),
        (3244.26, d5, None),  # 5
        (-543.38, 3.0, 1.80518),
        (-59.953, 1.0, 1.717),
        (56.327, 4.5, None),
        (-58.963, 1.0, 1.713),
        (66.292, 2.7, 1.80518),  # 10
        (643.454, d11, None),
        (108.117, 6.0, 1.51835),
        (-36.4, 1.0, 1.71736),
        (-68.495, d14, None),
        (59.608, 4.5, 1.50137),  # 15
        (-89.577, 7.5, None),
        (-65.081, 1.5, 1.71736),
        (-3218.0, 0.2, None),
        (26.949, 4.9, 1.5168),
        (31.637, 49.0, None),  # 20
        (-20.2, 1.5, 1.713),
        (-46.508, 0.2, None),
        (184.131, 3.5, 1.57501),
        (-49.324, d24, None),  # 24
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
