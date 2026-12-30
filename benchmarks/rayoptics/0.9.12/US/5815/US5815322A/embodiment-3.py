"""Zoom lens, 16 elements, 12.01 to 234 mm, f/1.6 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.6  # no value depends on it

POSITIONS = {  # d5, d12, d15, d33
    1: (2.0, 63.4, 35.22, 0.0),
    2: (59.34, 6.16, 35.12, 0.0),
    3: (80.9, 17.29, 2.44, 0.0),
}


def rows(d5, d12, d15, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (151.258, 2.8, 1.7847),  # 1
        (84.538, 14.41, 1.618),
        (-644.58, 0.19, None),
        (92.764, 8.0, 1.497),
        (264.927, d5, None),  # 5
        (159.493, 1.89, 1.618),
        (48.238, 5.9, None),
        (-354.221, 6.26, 1.84666),
        (-48.062, 1.99, 1.79453),
        (-924.54, 3.38, None),  # 10
        (-55.348, 1.6, 1.72916),
        (186.546, d12, None),
        (-71.085, 1.66, 1.62),
        (17.261, 2.88, 1.80518),
        (35.428, d15, None),  # 15
        (0.0, 0.5, 1.51633),
        (0.0, 1.0, None),
        (0.0, 3.0, None),
        (206.388, 4.81, 1.804),
        (-105.253, 0.1, None),  # 20
        (79.867, 3.73, 1.704),
        (7149.677, 0.1, None),
        (54.143, 7.05, 1.48749),
        (-51.224, 1.43, 1.80518),
        (194.522, 0.1, None),  # 25
        (25.511, 4.5, 1.497),
        (62.363, 14.0, None),
        (19.509, 2.39, 1.7495),
        (13.157, 6.98, None),
        (35.332, 3.7, 1.51633),  # 30
        (-78.91, 19.5, None),
        (0.0, 3.5, 1.51633),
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
