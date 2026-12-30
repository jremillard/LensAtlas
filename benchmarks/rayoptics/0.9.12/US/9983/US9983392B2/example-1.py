"""Projection zoom lens, 18 elements, 36.7 to 22.47 mm, f/2.48 to 2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d10, d14, d16, d23, d35
    1: (9.8, 6.97, 1.0, 39.34, 3.88, 18.67),
    2: (9.8, 6.82, 18.09, 22.4, 12.89, 9.66),
    3: (9.8, 34.47, 3.29, 9.55, 21.55, 1.0),
}


def rows(d8, d10, d14, d16, d23, d35):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (94.14, 11.16, 1.5168),  # 1
        (-43786.25, 0.2, None),
        (85.92, 3.68, 1.58913),
        (40.07, 11.43, None),
        (260.81, 2.76, 1.497),  # 5
        (42.43, 14.67, None),
        (-49.22, 2.46, 1.69895),
        (282.87, d8, None),
        (-89.98, 4.83, 1.8061),
        (-46.89, d10, None),  # 10
        (-50.49, 2.39, 1.56732),
        (464.22, 2.01, None),
        (842.62, 6.02, 1.72916),
        (-63.02, d14, None),
        (66.56, 5.02, 1.7725),  # 15
        (771.19, d16, None),
        (145.3, 2.3, 1.48749),
        (42.14, 6.35, None),
        (-50.67, 2.15, 1.51742),
        (90.24, 6.7, None),  # 20
        (96.56, 4.15, 1.80809),
        (-198.04, 2.02, None),
        (0.0, d23, None),
        (779.38, 7.64, 1.437),
        (-31.0, 2.46, None),  # 25
        (-28.23, 1.89, 1.8061),
        (-70.29, 1.0, None),
        (75.76, 7.15, 1.497),
        (-58.54, 16.67, None),
        (119.5, 4.78, 1.55032),  # 30
        (-75.87, 4.82, None),
        (-55.53, 1.8, 1.8061),
        (41.84, 4.27, None),
        (52.38, 8.89, 1.437),
        (-50.69, d35, None),  # 35
        (61.46, 4.66, 1.6968),
        (0.0, 19.0, None),
        (0.0, 25.0, 1.5168),
        (0.0, 3.0, None),
        (0.0, 1.1, 1.48749),  # 40
        (0.0, 0.7, None),  # 41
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
