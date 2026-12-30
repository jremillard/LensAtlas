"""Endoscope objective, 10 elements, 1.06 to 2.17 mm, f/7.97 to 12.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.053  # no value depends on it

POSITIONS = {  # d9, d13, d23
    1: (0.16, 2.67, -0.0002321586),
    2: (2.44, 0.39, -0.03828865),
}


def rows(d9, d13, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3227, 1.883),  # 1
        (1.0532, 0.5275, None),
        (0.0, 0.3848, 1.514),
        (0.0, 0.7409, None),
        (-4.2301, 0.3103, 1.84666),  # 5
        (4.2301, 0.633, 1.51633),
        (-1.5714, 0.2172, None),
        (4.0253, 0.5275, 1.6968),
        (-4.0253, d9, None),
        (0.0, 0.1446, None),  # 10
        (-3.054, 0.1862, 1.6968),
        (1.415, 0.4468, 1.80518),
        (2.8039, d13, None),
        (0.0, 0.8502, 1.72916),
        (-3.3221, 0.1241, None),  # 15
        (3.3221, 0.8502, 1.72916),
        (0.0, 0.2023, None),
        (-9.2123, 0.3103, 1.84666),
        (2.2156, 1.3033, 1.6228),
        (-13.87, 0.1179, None),  # 20
        (0.0, 0.2482, 1.51633),
        (0.0, 3.0647, None),
        (0.0, d23, None),  # 23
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
print(json.dumps(out))
