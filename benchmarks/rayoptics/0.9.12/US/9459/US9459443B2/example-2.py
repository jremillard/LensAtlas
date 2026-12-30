"""Endoscope objective, 10 elements, 1 to 1.002 mm, f/3.754 to 3.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d11
    1: (0.46642, 2.91113),
    2: (1.05683, 2.32071),
}


def rows(d8, d11):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.6018, 1.883),  # 1
        (1.7838, 0.6623, None),
        (0.0, 0.015, None),
        (0.0, 0.9027, 1.521),
        (0.0, 0.3009, None),  # 5
        (-5.8632, 0.4514, 1.883),
        (3.0388, 0.7523, 1.58144),
        (-262.6157, d8, None),
        (3.4555, 1.0532, 1.58267),
        (-1.9593, 0.6018, 1.816),  # 10
        (188.3682, d11, None),
        (0.0, 0.1505, None),
        (6.6902, 0.4514, 1.883),
        (1.7629, 0.9027, 1.80518),
        (4.8177, 0.0752, None),  # 15
        (2.6152, 1.2037, 1.58144),
        (-4.6255, 0.1204, None),
        (3.3881, 1.2037, 1.51823),
        (-1.8055, 0.4514, 1.92286),
        (-14.9878, 0.7064, None),  # 20
        (0.0, 0.0451, None),
        (0.0, 0.0497, 1.53),
        (0.0, 5.4285, 1.72916),
        (0.0, 0.015, 1.51),
        (0.0, 0.7523, 1.61062),  # 25
        (0.0, 0.3009, None),  # 26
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
