"""Endoscope objective, 9 elements, 1 to 0.996 mm, f/3.758 to 3.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d9, d11
    1: (0.34913, 3.02798),
    2: (2.58407, 0.79304),
}


def rows(d9, d11):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.6034, 1.883),  # 1
        (1.6946, 0.664, None),
        (0.0, 0.0151, None),
        (0.0, 0.9051, 1.521),
        (0.0, 0.3017, None),  # 5
        (-16.6193, 0.6034, 1.883),
        (3.563, 1.1341, None),
        (5.9529, 0.9049, 1.53172),
        (-7.521, d9, None),
        (2.8889, 0.778, 1.497),  # 10
        (2.9891, d11, None),
        (0.0, 0.1508, None),
        (21.2097, 0.4532, 1.883),
        (1.3996, 0.8955, 1.80518),
        (6.6235, 0.1438, None),  # 15
        (2.4518, 1.0559, 1.53172),
        (-3.4187, 0.1508, None),
        (3.6407, 0.9051, 1.58144),
        (-1.743, 0.4572, 1.92286),
        (-91.7614, 0.6946, None),  # 20
        (0.0, 0.0588, None),
        (0.0, 0.0498, 1.53),
        (0.0, 5.4425, 1.72916),
        (0.0, 0.0151, 1.51),
        (0.0, 0.7542, 1.61062),  # 25
        (0.0, 0.3017, None),  # 26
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
