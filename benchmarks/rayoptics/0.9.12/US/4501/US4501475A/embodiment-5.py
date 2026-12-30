"""Zoom lens, 18 elements, 35.13 to 104.83 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d22, d28, d30
    1: (2.0, 31.0, 9.8, 0.2, 36.00246),
    2: (16.5, 16.5, 5.0, 19.5, 36.00317),
    3: (30.0, 3.0, 5.02, 32.98, 36.00139),
}


def rows(d5, d12, d22, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (-519.654, 2.0, 1.80518),  # 1
        (179.756, 6.0, 1.6223),
        (-184.513, 0.2, None),
        (57.973, 4.0, 1.6968),
        (322.429, d5, None),  # 5
        (-2191.042, 1.2, 1.816),
        (22.133, 6.55, None),
        (-87.25, 2.8, 1.80518),
        (-41.868, 1.2, 1.816),
        (1326.117, 0.2, None),  # 10
        (38.36, 3.0, 1.80518),
        (94.963, d12, None),
        (42.106, 4.5, 1.62299),
        (-22.222, 1.0, 1.80518),
        (-50.884, 0.2, None),  # 15
        (27.161, 3.5, 1.6968),
        (-107.726, 1.75, None),
        (515.712, 3.0, 1.80518),
        (-31.917, 1.2, 1.816),
        (65.113, 2.6, None),  # 20
        (-34.928, 1.0, 1.7859),
        (31.051, d22, None),
        (-51.728, 4.0, 1.713),
        (-26.68, 1.0, 1.80518),
        (-34.046, 0.2, None),  # 25
        (480.267, 1.0, 1.834),
        (24.973, 6.8, 1.58913),
        (-55.606, d28, None),
        (64.267, 5.8, 1.56873),
        (-367.464, d30, None),  # 30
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
