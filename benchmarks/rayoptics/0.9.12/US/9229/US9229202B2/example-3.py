"""Zoom lens, 21 elements, 8.88 to 170.51 mm, f/1.89 to 2.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.44  # no value depends on it

POSITIONS = {  # d5, d9, d17, d20
    1: (7.07, 0.85, 54.34, 3.88),
    2: (5.26, 41.4, 7.85, 9.82),
    3: (0.71, 51.96, 6.37, 0.73),
}


def rows(d5, d9, d17, d20):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (-427.4623, 2.4, 1.755199),  # 1
        (92.136, 11.75, 1.43875),
        (-295.8081, 0.15, None),
        (382.8176, 4.99, 1.496999),
        (-382.8176, d5, None),  # 5
        (93.4472, 8.08, 1.729157),
        (0.0, 0.12, None),
        (67.7042, 5.33, 1.804),
        (135.1389, d9, None),
        (62.5508, 0.82, 1.834807),  # 10
        (13.8139, 5.68, None),
        (-48.5431, 0.82, 1.834807),
        (37.3173, 1.34, None),
        (25.8463, 5.81, 1.84666),
        (-35.1569, 0.51, None),  # 15
        (-26.6573, 0.9, 1.882997),
        (172.8186, d17, None),
        (-28.422, 0.9, 1.743198),
        (45.11, 2.85, 1.84666),
        (0.0, d20, None),  # 20
        (0.0, 2.41, None),
        (111.0172, 5.25, 1.603112),
        (-38.9571, 0.12, None),
        (505.0781, 2.5, 1.808095),
        (-115.0534, 0.12, None),  # 25
        (79.8859, 6.81, 1.48749),
        (-31.965, 1.2, 1.903658),
        (-299.1855, 34.24, None),
        (119.8789, 5.2, 1.518229),
        (-46.5487, 0.23, None),  # 30
        (40.581, 7.03, 1.48749),
        (-40.581, 1.3, 1.834807),
        (27.3325, 1.29, None),
        (30.5064, 10.01, 1.51633),
        (-24.344, 1.25, 1.834),  # 35
        (-199.8071, 0.12, None),
        (65.5161, 6.32, 1.567322),
        (-38.7846, 0.0, None),
        (0.0, 33.0, 1.608589),
        (0.0, 13.2, 1.516329),  # 40
        (0.0, 10.48, None),  # 41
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
