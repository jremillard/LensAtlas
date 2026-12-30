"""Zoom lens, 16 elements, 97 to 41 mm, f/3 to 2.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d16, d33
    1: (59.263, 4.0, 1.8, 3.660588),
    2: (29.894, 31.978, 3.191, 3.660373),
    3: (0.835, 62.221, 2.007, 3.660779),
}


def rows(d5, d11, d16, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (198.414, 4.0, 1.80518),  # 1
        (105.906, 8.8, 1.62041),
        (-5516.328, 0.3, None),
        (150.403, 5.0, 1.62041),
        (607.862, d5, None),  # 5
        (132.603, 2.5, 1.43388),
        (29.843, 15.5, None),
        (-97.971, 2.0, 1.43388),
        (75.321, 0.3, None),
        (45.266, 4.0, 1.7495),  # 10
        (77.174, d11, None),
        (-54.183, 1.5, 1.43388),
        (43.307, 3.0, None),
        (45.905, 3.0, 1.7495),
        (67.921, 1.2, None),  # 15
        (0.0, d16, None),
        (486.251, 3.0, 1.6968),
        (-80.411, 0.3, None),
        (44.843, 5.2, 1.62041),
        (-60.001, 1.5, 1.70154),  # 20
        (90.675, 0.3, None),
        (36.764, 1.7, 1.43388),
        (29.328, 48.0, None),
        (635.437, 10.3, 1.43388),
        (-36.68, 1.5, None),  # 25
        (-36.802, 2.8, 1.7495),
        (-67.133, 0.3, None),
        (376.631, 6.0, 1.43388),
        (-92.979, 0.3, None),
        (115.076, 5.5, 1.43388),  # 30
        (-275.071, 5.0, None),
        (0.0, 105.5, 1.5168),
        (0.0, d33, None),  # 33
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
