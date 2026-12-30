"""Zoom photo system for a microscope, 45 to 360 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d17, d25
    1: (83.259, 8.032, 0.782, 39.831),
    2: (49.445, 7.404, 15.407, 59.65),
    3: (1.996, 82.045, 20.761, 27.103),
}


def rows(d8, d11, d17, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (0.0, 121.0, None),  # 1
        (86.4522, 4.36, 1.48749),
        (-104.53, 0.34, None),
        (152.9995, 3.9661, 1.497),
        (-62.2291, 2.9996, 1.834),  # 5
        (-1231.9922, 50.1501, None),
        (78.5162, 4.1, 1.48749),
        (-147.3165, d8, None),
        (162.9484, 2.0, 1.755),
        (17.845, 1.5, 1.7847),  # 10
        (33.4446, d11, None),
        (0.0, 1.0, None),
        (16.2349, 4.5112, 1.76182),
        (8.6452, 2.7573, 1.497),
        (-70.5196, 2.6559, None),  # 15
        (29.9158, 1.9672, 1.741),
        (-59.0331, d17, None),
        (0.0, 6.0, None),
        (24.2288, 1.2, 1.755),
        (9.0169, 5.3871, None),  # 20
        (-8.1925, 1.4989, 1.8061),
        (19.6718, 3.968, 1.6779),
        (-13.4586, 0.1, None),
        (64.0287, 2.6335, 1.755),
        (-17.5014, d25, None),  # 25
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
