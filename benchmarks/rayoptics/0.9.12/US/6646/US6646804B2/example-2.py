"""Zoom lens, 22 elements, 72.5 to 195 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12, d19, d25, d43
    1: (8.93, 0.15, 29.97, 4.3, 56.289321),
    2: (9.27, 10.75, 23.17, 0.15, 56.295289),
    3: (11.58, 23.45, 0.15, 8.16, 56.291447),
}


def rows(d8, d12, d19, d25, d43):
    """Surfaces 1 to 43: radius (0 is flat), thickness, index."""
    return [
        (356.432, 2.8, 1.801),  # 1
        (105.963, 0.51, None),
        (115.226, 5.09, 1.48749),
        (324.799, 0.15, None),
        (121.032, 7.19, 1.48749),  # 5
        (-1610.69, 0.15, None),
        (75.548, 7.13, 1.48749),
        (210.911, d8, None),
        (57.175, 3.0, 1.7847),
        (45.651, 1.45, None),  # 10
        (51.733, 9.75, 1.48749),
        (1094.956, d12, None),
        (212.158, 1.4, 1.83481),
        (30.453, 7.08, None),
        (-79.314, 1.4, 1.51633),  # 15
        (35.144, 6.61, 1.84666),
        (-4959.33, 3.19, None),
        (-46.447, 1.4, 1.7725),
        (-281.544, d19, None),
        (-696.658, 6.95, 1.497),  # 20
        (-30.928, 0.5, None),
        (-30.664, 1.45, 1.8044),
        (-51.445, 0.15, None),
        (142.742, 3.22, 1.83481),
        (-424.715, d25, None),  # 25
        (0.0, 0.3, None),
        (39.801, 6.0, 1.7725),
        (72.709, 11.28, None),
        (56.87, 2.0, 1.7847),
        (22.764, 0.15, None),  # 30
        (23.291, 6.5, 1.51633),
        (-138.022, 3.5, None),
        (-687.332, 3.16, 1.84666),
        (-51.923, 1.0, 1.66755),
        (52.1, 2.25, None),  # 35
        (-182.246, 1.5, 1.56873),
        (46.916, 4.81, None),
        (65.955, 11.5, 1.497),
        (-23.351, 0.15, None),
        (-23.857, 2.0, 1.874),  # 40
        (-55.118, 3.99, None),
        (66.661, 5.0, 1.80518),
        (217.647, d43, None),  # 43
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
