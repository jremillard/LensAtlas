"""Zoom lens, 7 elements, 100 to 150 mm, f/4.6 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d14
    1: (3.54, 3.2, 59.015094),
    2: (13.1, 37.05, 25.229111),
}


def rows(d6, d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (40.99, 5.39, 1.713),  # 1
        (1273.66, 16.1, None),
        (-47.59, 0.98, 1.68893),
        (69.61, 0.32, None),
        (106.2, 1.89, 1.744),  # 5
        (-64.76, d6, None),
        (49.46, 1.23, 1.76182),
        (24.62, d8, None),
        (-36.64, 4.19, 1.54771),
        (-567.6, 6.52, None),  # 10
        (406.96, 6.5, 1.834),
        (-109.74, 11.85, None),
        (121.48, 11.96, 1.713),
        (-89.83, d14, None),  # 14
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
