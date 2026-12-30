"""Zoom lens, 16 elements, 51.3 to 292.8 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d19, d29
    1: (1.69, 96.95, 2.7, 98.49),
    2: (44.19, 43.98, 13.17, 98.49),
    3: (86.69, 1.72, 12.93, 98.49),
}


def rows(d5, d12, d19, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (554.732, 4.0, 1.834),  # 1
        (113.716, 13.25, 1.497),
        (-287.872, 0.2, None),
        (106.765, 8.58, 1.56873),
        (-6235.324, d5, None),  # 5
        (527.828, 2.2, 1.7725),
        (60.733, 4.93, None),
        (-231.597, 2.0, 1.6968),
        (51.726, 6.28, 1.80518),
        (-1012.08, 2.62, None),  # 10
        (-75.605, 2.0, 1.6968),
        (-1546.937, d12, None),
        (116.652, 3.51, 1.56873),
        (-158.719, 0.15, None),
        (85.589, 1.7, 1.80518),  # 15
        (42.12, 6.09, 1.497),
        (-178.919, 0.15, None),
        (78.817, 3.13, 1.51633),
        (-1026.131, d19, None),
        (0.0, 4.19, None),  # 20
        (-54.921, 1.3, 1.6968),
        (209.218, 0.2, None),
        (21.9, 3.14, 1.7552),
        (39.727, 1.15, None),
        (92.936, 1.5, 1.6968),  # 25
        (22.391, 9.55, None),
        (-872.268, 1.3, 1.6727),
        (38.896, 4.92, 1.58913),
        (-35.733, d29, None),  # 29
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
