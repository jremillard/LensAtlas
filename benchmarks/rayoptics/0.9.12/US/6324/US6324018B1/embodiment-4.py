"""Zoom lens, 15 elements, 28.958 to 173.982 mm, f/4.46 to 7.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d30
    1: (0.869, 18.24, 8.338, 37.181203),
    2: (19.191, 7.042, 2.416, 72.18609),
    3: (38.753, 1.2, 0.7, 80.691687),
}


def rows(d5, d13, d20, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (93.155, 2.8, 1.84666),  # 1
        (57.825, 8.7, 1.48749),
        (-342.981, 0.2, None),
        (47.599, 4.85, 1.48749),
        (184.187, d5, None),  # 5
        (80.819, 1.65, 1.7725),
        (15.682, 5.05, None),
        (-56.407, 1.3, 1.7725),
        (27.582, 0.2, None),
        (23.611, 3.75, 1.84666),  # 10
        (-91.859, 1.25, None),
        (-24.112, 1.3, 1.741),
        (-167.738, d13, None),
        (0.0, 0.65, None),
        (34.059, 2.8, 1.497),  # 15
        (-39.784, 0.2, None),
        (51.563, 2.1, 1.48749),
        (-96.456, 2.557, None),
        (-29.599, 1.25, 1.80518),
        (-81.881, d20, None),  # 20
        (34.353, 3.5, 1.56384),
        (283.363, 7.777, None),
        (-64.167, 1.65, 1.72916),
        (41.187, 0.677, None),
        (86.31, 3.7, 1.51633),  # 25
        (-25.043, 0.15, None),
        (46.002, 4.2, 1.51742),
        (-69.503, 2.999, None),
        (-20.959, 1.5, 1.8044),
        (-40.119, d30, None),  # 30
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
