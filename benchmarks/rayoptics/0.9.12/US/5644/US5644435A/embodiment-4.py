"""Zoom projection lens, 9 elements, 117 to 187.2 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d19
    1: (3718.5, 44.39, 190.9915),
    2: (3717.3, 18.3, 226.0664),
    3: (3716.2, 2.0, 261.8357),
}


def rows(d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (82.40889, 3.8, 1.743999),  # 1
        (47.3828, 5.77, None),
        (69.10868, 3.8, 1.743999),
        (55.77233, 13.35, None),
        (-215.22899, 3.8, 1.717),  # 5
        (157.62753, 0.3, None),
        (75.68153, 8.0, 1.698944),
        (689.68823, d8, None),
        (167.22555, 6.0, 1.650201),
        (-380.66395, 0.3, None),  # 10
        (80.08665, 5.0, 1.589002),
        (193.65097, 20.03, None),
        (0.0, 5.06, None),
        (-65.18179, 3.8, 1.756897),
        (128.38192, 5.63, None),  # 15
        (-156.34279, 7.68, 1.612717),
        (-73.20968, 0.3, None),
        (288.32988, 8.0, 1.589128),
        (-65.44143, d19, None),  # 19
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
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
