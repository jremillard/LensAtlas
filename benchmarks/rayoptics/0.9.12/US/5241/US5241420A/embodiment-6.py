"""Zoom lens, 16 elements, 36.17 to 131.51 mm, f/4.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d29, d31
    1: (0.95, 17.5, 8.267, 3.88, 41.807467),
    2: (13.696, 8.885, 4.703, 15.98, 41.808567),
    3: (23.55, 0.74, 2.83, 29.357, 41.810547),
}


def rows(d5, d14, d21, d29, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (105.9429, 1.94, 1.80518),  # 1
        (51.844, 5.6, 1.60311),
        (-316.7682, 0.15, None),
        (31.4876, 4.0, 1.497),
        (69.0005, d5, None),  # 5
        (58.1533, 1.05, 1.7859),
        (14.7526, 4.35, None),
        (-47.3835, 0.85, 1.7725),
        (75.9347, 0.1, None),
        (28.2357, 3.5, 1.84666),  # 10
        (-29.9043, 0.81, 1.7725),
        (-150.6929, 0.7692, None),
        (-29.6976, 0.85, 1.8503),
        (-420.0608, d14, None),
        (0.0, 1.1, None),  # 15
        (41.5793, 2.38, 1.603),
        (-47.0682, 0.15, None),
        (35.8643, 2.48, 1.50378),
        (-260.0258, 0.545, None),
        (-34.2587, 1.21, 1.80518),  # 20
        (-409.2064, d21, None),
        (72.5368, 2.46, 1.74077),
        (-72.1309, 1.1599, None),
        (40.4038, 2.0, 1.80518),
        (18.5915, 2.1, None),  # 25
        (85.7494, 2.32, 1.48749),
        (-60.3714, 2.0, None),
        (18.1062, 2.64, 1.51728),
        (19.6489, d29, None),
        (46.0868, 2.2, 1.51728),  # 30
        (37.8442, d31, None),  # 31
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
