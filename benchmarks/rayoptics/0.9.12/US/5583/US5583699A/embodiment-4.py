"""Zoom lens, 12 elements, 1 to 11.41 mm, f/1.85 to 1.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d13, d18, d23, d25
    1: (0.22, 5.52, 2.12, 1.02, 0.8700549),
    2: (3.28, 2.47, 1.43, 1.72, 0.8635204),
    3: (5.31, 0.44, 1.83, 1.31, 0.8645955),
}


def rows(d7, d13, d18, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (23.113, 0.3061, 1.84666),  # 1
        (7.736, 1.1641, 1.51633),
        (83.1025, 0.0408, None),
        (17.3968, 0.63, 1.72),
        (-212.2231, 0.0408, None),  # 5
        (5.6836, 0.8489, 1.72),
        (16.7357, d7, None),
        (13.5151, 0.1633, 1.7725),
        (1.4751, 0.7513, None),
        (-4.0496, 0.1429, 1.6968),  # 10
        (3.0691, 0.2044, None),
        (3.0462, 0.4043, 1.84666),
        (21.078, d13, None),
        (0.0, 0.2449, None),
        (4.6349, 0.5607, 1.66672),  # 15
        (-4.6349, 0.0851, None),
        (-2.9879, 0.2041, 1.68893),
        (-5.1198, d18, None),
        (4.2375, 0.1633, 1.84666),
        (1.9591, 0.5711, 1.51633),  # 20
        (-10.7492, 0.0306, None),
        (3.8768, 0.4255, 1.48749),
        (-14.1764, d23, None),
        (0.0, 1.0204, 1.51633),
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
