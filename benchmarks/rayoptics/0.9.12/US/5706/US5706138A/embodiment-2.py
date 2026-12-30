"""Zoom lens, 14 elements, 8.24 to 116.5 mm, f/1.7 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.41  # no value depends on it

POSITIONS = {  # d5, d10, d12, d30
    1: (0.92, 40.11, 4.44, 0.0),
    2: (30.26, 5.08, 10.13, 0.0),
    3: (38.86, 5.8, 0.82, 0.0),
}


def rows(d5, d10, d12, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (110.903, 2.0, 1.80518),  # 1
        (47.034, 10.8, 1.62041),
        (-348.942, 0.1, None),
        (44.732, 5.8, 1.71299),
        (146.536, d5, None),  # 5
        (77.586, 1.3, 1.804),
        (13.25, 5.7, None),
        (-17.75, 1.4, 1.6968),
        (17.75, 3.2, 1.84666),
        (-218.7, d10, None),  # 10
        (-27.17, 1.4, 1.6968),
        (-249.207, d12, None),
        (0.0, 0.5, 1.51633),
        (0.0, 1.0, None),
        (0.0, 2.8, None),  # 15
        (-401.207, 3.73, 1.6228),
        (-31.447, 0.1, None),
        (73.718, 4.2, 1.56384),
        (-59.425, 0.43, None),
        (41.057, 7.0, 1.48749),  # 20
        (-29.107, 1.6, 1.78472),
        (-170.68, 27.62, None),
        (44.369, 2.2, 1.51633),
        (-318.66, 0.1, None),
        (33.558, 1.2, 1.83481),  # 25
        (11.169, 1.01, None),
        (12.758, 4.0, 1.51633),
        (-27.711, 11.83, None),
        (0.0, 3.5, 1.49782),
        (0.0, d30, None),  # 30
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
