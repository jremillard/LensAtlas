"""Zoom lens, 11 elements, 70 to 136 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d16, d22
    1: (61.12, 5.75, 76.805465),
    2: (24.05, 3.3, 101.018635),
    3: (1.1, 1.01, 129.470873),
}


def rows(d8, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (150.649, 8.0, 1.72916),  # 1
        (-735.3, 0.2, None),
        (-5269.61, 3.0, 1.834),
        (44.106, 13.29, None),
        (-203.686, 2.8, 1.60311),  # 5
        (178.82, 5.36, None),
        (83.982, 6.5, 1.80518),
        (833.236, d8, None),
        (97.607, 6.2, 1.7725),
        (-208.329, 0.2, None),  # 10
        (51.744, 8.43, 1.713),
        (128.585, 7.0, None),
        (-173.199, 12.0, 1.80518),
        (44.022, 5.12, None),
        (132.122, 8.46, 1.67),  # 15
        (-75.081, d16, None),
        (-3077.663, 4.0, 1.57845),
        (-70.825, 0.2, None),
        (-98.25, 2.0, 1.816),
        (65.844, 1.2, None),  # 20
        (94.611, 4.5, 1.804),
        (-302.17, d22, None),  # 22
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
