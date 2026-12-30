"""Zoom lens, 7 elements, 10 to 20 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.5  # no value depends on it

POSITIONS = {  # d2, d6, d8, d22
    1: (0.6, 0.8, 10.982, 0.06701672),
    2: (5.783, 1.26, 5.338, 0.06730012),
    3: (10.282, 0.8, 1.3, 0.06700651),
}


def rows(d2, d6, d8, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (24.884, 3.2, 1.6968),  # 1
        (0.0, d2, None),
        (0.0, 0.9, 1.6968),
        (10.034, 2.1, None),
        (-28.6323, 0.9, 1.6968),  # 5
        (38.4081, d6, None),
        (23.7772, 1.7, 1.84666),
        (0.0, d8, None),
        (0.0, 1.5, None),
        (10.9097, 2.3, 1.7725),  # 10
        (-16.5304, 0.25, None),
        (-10.1448, 3.0035, 1.84666),
        (10.1448, 0.6923, None),
        (20.7425, 2.5, 1.85026),
        (-9.7364, 4.0, None),  # 15
        (0.0, 9.4, 1.51633),
        (0.0, 5.1, 1.54771),
        (0.0, 0.9, None),
        (0.0, 0.7, 1.51633),
        (0.0, 0.31, None),  # 20
        (0.0, 0.6, 1.48749),
        (0.0, d22, None),  # 22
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
