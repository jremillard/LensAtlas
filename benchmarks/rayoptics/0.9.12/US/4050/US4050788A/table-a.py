"""Zoom lens, 17 elements, 0.4 to 1.91 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.02  # no value depends on it

POSITIONS = {  # d7, d12, d14, d31
    1: (0.038, 1.204, 0.024, 0.4266577),
    2: (0.763, 0.368, 0.135, 0.4253413),
    3: (1.097, 0.145, 0.024, 0.4224957),
}


def rows(d7, d12, d14, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (9.929, 0.1, 1.805),  # 1
        (2.044, 0.38, 1.606),
        (0.0, 0.01, None),
        (2.482, 0.21, 1.62),
        (7.189, 0.01, None),  # 5
        (1.947, 0.28, 1.691),
        (8.453, d7, None),
        (6.21, 0.05, 1.691),
        (0.629, 0.21, None),
        (-1.112, 0.05, 1.62),  # 10
        (0.888, 0.14, 1.805),
        (5.048, d12, None),
        (-0.782, 0.05, 1.744),
        (-1.899, d14, None),
        (0.0, 0.14, 1.62),  # 15
        (-1.131, 0.01, None),
        (2.659, 0.12, 1.62),
        (-4.235, 0.04, None),
        (0.0, 0.25, 1.517),
        (0.0, 0.14, None),  # 20
        (3.948, 0.16, 1.72),
        (-2.475, 0.01, None),
        (0.676, 0.3, 1.664),
        (-0.835, 0.05, 1.805),
        (2.399, 0.07, None),  # 25
        (-1.295, 0.11, 1.847),
        (0.522, 0.19, None),
        (2.482, 0.17, 1.713),
        (-0.576, 0.01, None),
        (0.7, 0.12, 1.641),  # 30
        (1.44, d31, None),  # 31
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
