"""Endoscope objective, 7 elements, 0.64 to 0.62 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.031  # no value depends on it

POSITIONS = {  # d7, d11, d25
    1: (0.01, 1.18, -0.017525),
    2: (1.41, 0.01, -0.059653),
}


def rows(d7, d11, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3, 1.883),  # 1
        (1.044, 0.51, None),
        (0.0, 0.4, 1.521),
        (0.0, 0.19, None),
        (-1.668, 0.41, 1.84666),  # 5
        (-1.756, 0.1, None),
        (0.0, d7, None),
        (0.0, 0.02, None),
        (2.07, 0.35, 1.84666),
        (2.0, 0.07, None),  # 10
        (0.0, d11, None),
        (0.0, 0.2, None),
        (0.0, 0.1, None),
        (6.829, 0.5, 1.883),
        (-2.715, 0.31, 1.71999),  # 15
        (-5.63, 0.31, None),
        (2.888, 0.89, 1.72916),
        (-1.087, 0.3, 1.95906),
        (-2.708, 0.32, None),
        (0.0, 0.4, 1.523),  # 20
        (0.0, 0.02, None),
        (0.0, 1.0, 1.51633),
        (0.0, 0.0, 1.513),
        (0.0, 0.65, 1.5051),
        (0.0, d25, None),  # 25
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
