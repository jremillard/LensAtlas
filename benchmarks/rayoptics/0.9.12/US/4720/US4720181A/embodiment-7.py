"""Zoom lens, 15 elements, 11.25 to 65 mm, f/1.23 to 1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.56  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (1.2, 30.219, 2.605, 7.66064),
    2: (16.875, 11.949, 5.2, 7.649447),
    3: (28.324, 3.5, 2.2, 7.571162),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (162.613, 2.0, 1.80518),  # 1
        (46.557, 9.3, 1.6918),
        (-160.769, 0.1, None),
        (40.6, 5.4, 1.691),
        (120.128, d5, None),  # 5
        (363.669, 1.0, 1.7725),
        (17.144, 4.45, None),
        (-21.412, 1.0, 1.691),
        (18.524, 4.0, 1.80518),
        (-686.341, d10, None),  # 10
        (-26.942, 1.0, 1.77551),
        (-208.243, d12, None),
        (-477.327, 4.2, 1.691),
        (-30.266, 0.1, None),
        (72.735, 4.2, 1.691),  # 15
        (-72.735, 2.5, None),
        (0.0, 7.0, None),
        (36.015, 4.3, 1.691),
        (-2984.094, 3.8, None),
        (-27.206, 1.3, 1.80518),  # 20
        (-145.916, 9.9, None),
        (54.202, 4.6, 1.691),
        (-43.54, 0.1, None),
        (24.771, 1.2, 1.80518),
        (14.522, 3.0, None),  # 25
        (27.815, 3.7, 1.691),
        (-158.588, 8.0, None),
        (0.0, 5.0, 1.5168),
        (0.0, d29, None),  # 29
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
