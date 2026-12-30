"""Zoom lens, 15 elements, 50 to 135 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d11, d13, d28
    1: (1e10, 1.673, 32.651, 9.207, 40.0),
    2: (1e10, 37.672, 3.292, 2.567, 40.0),
    3: (422.525, 6.353, 35.91, 10.948, 40.0),
}


def rows(d5, d11, d13, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (117.081, 1.75, 1.80518),  # 1
        (54.849, 8.0, 1.6779),
        (282.548, 0.1, None),
        (72.149, 5.2, 1.66672),
        (501.276, d5, None),  # 5
        (-651.355, 1.3, 1.6968),
        (22.627, 4.55, None),
        (-236.588, 1.2, 1.6583),
        (73.295, 0.5, None),
        (33.063, 3.2, 1.80518),  # 10
        (107.604, d11, None),
        (-49.39, 1.2, 1.67025),
        (-143.455, d13, None),
        (302.318, 3.2, 1.717),
        (-56.42, 0.1, None),  # 15
        (42.09, 5.0, 1.5725),
        (-91.578, 1.0, 1.79631),
        (282.945, 0.1, None),
        (25.063, 5.5, 1.51823),
        (-457.824, 1.0, None),  # 20
        (-361.839, 2.0, 1.79504),
        (30.961, 10.0, None),
        (165.161, 3.0, 1.5168),
        (-133.734, 19.764, None),
        (-17.944, 2.0, 1.67003),  # 25
        (-26.804, 0.1, None),
        (-180.359, 4.5, 1.66755),
        (-49.376, d28, None),  # 28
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
