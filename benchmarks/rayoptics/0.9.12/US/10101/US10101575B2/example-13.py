"""Endoscope objective, 9 elements, 1.11 to 1.4 mm, f/7.62 to 7.37. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.055  # no value depends on it

POSITIONS = {  # d7, d11, d23
    1: (0.2, 1.9, -0.100672),
    2: (1.8, 0.3, -0.689361),
}


def rows(d7, d11, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.35, 1.883),  # 1
        (1.108, 1.18, None),
        (-2.043, 1.57, 1.72916),
        (-2.391, 0.05, None),
        (5.855, 1.03, 1.7725),  # 5
        (-2.46, 0.34, 1.92286),
        (-4.244, d7, None),
        (0.0, 0.03, None),
        (0.0, 0.3, 1.7725),
        (1.358, 0.5, 1.5927),  # 10
        (9.321, d11, None),
        (4.364, 1.4, 1.48749),
        (-3.267, 0.05, None),
        (5.198, 1.7, 1.48749),
        (-2.13, 0.24, 1.95906),  # 15
        (-5.691, 0.3, None),
        (0.0, 0.03, None),
        (0.0, 0.4, 1.523),
        (0.0, 0.72, None),
        (0.0, 0.75, 1.51633),  # 20
        (0.0, 0.01, 1.513),
        (0.0, 0.65, 1.5051),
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
