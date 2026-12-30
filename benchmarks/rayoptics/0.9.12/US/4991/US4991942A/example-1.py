"""Zoom lens, 12 elements, 12.24 to 39.26 mm, f/2 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.61  # no value depends on it

POSITIONS = {  # d5, d11, d12, d22, d24
    1: (2.01, 17.66, 6.73, 5.0, 7.61),
    2: (10.11, 9.56, 4.31, 7.43, 7.61),
    3: (18.21, 1.46, 1.51, 10.22, 7.61),
}


def rows(d5, d11, d12, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (131.8, 1.5, 1.80518),  # 1
        (51.6, 5.2, 1.51633),
        (-78.48, 0.2, None),
        (30.53, 3.2, 1.60311),
        (71.8, d5, None),  # 5
        (52.08, 1.0, 1.8061),
        (16.45, 2.6, None),
        (-23.16, 1.0, 1.7725),
        (16.0, 1.1, None),
        (19.49, 3.0, 1.84666),  # 10
        (-601.48, d11, None),
        (0.0, d12, None),
        (33.16, 1.0, 1.68893),
        (16.65, 0.5, None),
        (33.36, 2.5, 1.63854),  # 15
        (-33.66, 0.15, None),
        (12.01, 3.0, 1.7725),
        (44.74, 2.58, None),
        (163.7, 3.0, 1.80518),
        (10.56, 2.71, None),  # 20
        (31.03, 2.3, 1.6968),
        (-20.83, d22, None),
        (0.0, 7.3, 1.51633),
        (0.0, d24, None),  # 24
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
