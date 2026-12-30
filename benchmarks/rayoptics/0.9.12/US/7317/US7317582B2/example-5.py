"""Zoom projection lens, 16 elements, 21.32 to 28.35 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d19, d25, d33, d35
    1: (40.8, 8.15, 2.43, 10.88, 5.481624),
    2: (4.5, 6.62, 3.95, 16.03, 6.622621),
}


def rows(d12, d19, d25, d33, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (92.3, 3.2, 1.78472),  # 1
        (61.092, 7.6, None),
        (100.539, 13.0, 1.58913),
        (-639.005, 0.5, None),
        (82.393, 2.7, 1.497),  # 5
        (35.903, 10.4, None),
        (127.653, 2.3, 1.497),
        (42.052, 24.0, None),
        (-89.136, 2.3, 1.497),
        (79.123, 0.7, None),  # 10
        (57.85, 10.0, 1.71736),
        (199.948, d12, None),
        (144.43, 2.2, 1.883),
        (46.361, 19.0, None),
        (109.95, 5.2, 1.71736),  # 15
        (-89.666, 15.1, None),
        (0.0, 10.0, None),
        (-67.922, 7.5, 1.56883),
        (-143.285, d19, None),
        (114.85, 2.1, 1.835),  # 20
        (48.013, 4.2, None),
        (61.255, 11.0, 1.497),
        (-196.811, 0.4, None),
        (110.43, 8.3, 1.4565),
        (-91.881, d25, None),  # 25
        (369.544, 2.1, 1.834),
        (53.799, 3.5, None),
        (452.303, 5.9, 1.497),
        (-69.395, 3.6, None),
        (-39.47, 1.8, 1.834),  # 30
        (-47.13, 0.5, None),
        (92.644, 11.5, 1.4565),
        (-51.636, d33, None),
        (0.0, 93.5, 1.5168),
        (0.0, d35, None),  # 35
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
print(json.dumps(out))
