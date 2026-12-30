"""Zoom lens, 18 elements, 254 to 980 mm, f/10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d14, d22, d31
    1: (1.83, 215.34, 21.06, 200.04923),
    2: (134.31, 65.08, 38.85, 199.998942),
    3: (232.82, 0.79, 4.62, 200.028372),
}


def rows(d7, d14, d22, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (500.0, 7.09, 1.497),  # 1
        (-646.382, 0.22, None),
        (322.505, 8.09, 1.497),
        (-696.315, 1.75, None),
        (-680.5, 4.28, 1.744),  # 5
        (360.0, 5.81, 1.56873),
        (1966.422, d7, None),
        (605.547, 2.65, 1.497),
        (174.75, 3.55, None),
        (-189.0, 2.8, 1.618),  # 10
        (0.0, 2.39, None),
        (-237.849, 3.68, 1.74077),
        (-99.34, 3.0, 1.51821),
        (957.523, d14, None),
        (816.5, 4.91, 1.497),  # 15
        (-172.273, 0.1, None),
        (270.359, 7.09, 1.618),
        (-105.738, 3.36, 1.64769),
        (-755.188, 0.1, None),
        (144.78, 3.68, 1.6968),  # 20
        (445.92, 2.64, 1.74077),
        (200.0, d22, None),
        (-288.35, 2.01, 1.7725),
        (143.66, 0.1, None),
        (101.0, 4.1, 1.5927),  # 25
        (868.0, 70.28, None),
        (814.439, 3.57, 1.80518),
        (0.0, 43.07, None),
        (79.199, 2.01, 1.74077),
        (122.016, 2.17, 1.83481),  # 30
        (58.575, d31, None),  # 31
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
