"""Zoom lens, 27 elements, 9.35 to 902.28 mm, f/1.85 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 30
EPD = 0.47  # no value depends on it

POSITIONS = {  # d10, d20, d29, d51
    1: (18.722, 313.655, 4.66, 20.092308),
    2: (214.43, 6.303, 116.304, 20.040081),
}


def rows(d10, d20, d29, d51):
    """Surfaces 1 to 51: radius (0 is flat), thickness, index."""
    return [
        (-485.47, 4.4, 1.80399),  # 1
        (515.493, 1.626, None),
        (530.014, 28.674, 1.43497),
        (-305.627, 27.5, None),
        (564.96, 17.767, 1.43497),  # 5
        (-640.799, 0.25, None),
        (279.932, 18.776, 1.43497),
        (77741.212, 0.25, None),
        (189.012, 13.9, 1.43986),
        (448.311, d10, None),  # 10
        (-4629.909, 2.1, 1.88813),
        (67.454, 6.842, None),
        (-165.471, 2.05, 1.82016),
        (141.626, 4.653, None),
        (-111.893, 2.02, 1.72056),  # 15
        (56.193, 6.96, 1.855),
        (278.966, 0.2, None),
        (103.338, 10.195, 1.81643),
        (-85.248, 2.0, 1.82016),
        (109.47, d20, None),  # 20
        (-331.74, 5.556, 1.57098),
        (-132.79, 0.2, None),
        (422.303, 2.3, 1.855),
        (122.801, 14.767, 1.49846),
        (-162.494, 0.2, None),  # 25
        (143.633, 9.369, 1.43986),
        (-585.433, 3.5, None),
        (178.213, 10.07, 1.43986),
        (-258.326, d29, None),
        (0.0, 9.5, None),  # 30
        (-66.424, 1.7, 1.75844),
        (58.128, 9.8, 1.81265),
        (-78.182, 1.7, 1.80644),
        (245.212, 20.36, None),
        (-76.57, 6.14, 1.51825),  # 35
        (-64.499, 11.7, None),
        (84.86, 6.55, 1.48915),
        (-144.75, 2.5, None),
        (279.305, 2.5, 1.88814),
        (43.884, 2.3, None),  # 40
        (44.015, 11.11, 1.51825),
        (-150.581, 2.5, None),
        (310.12, 2.5, 1.83931),
        (46.414, 14.4, 1.48915),
        (-88.219, 0.2, None),  # 45
        (80.512, 2.0, 1.83946),
        (39.013, 8.6, 1.52032),
        (-135.119, 0.0, None),
        (0.0, 21.54, 1.51825),
        (0.0, 33.0, 1.58565),  # 50
        (0.0, d51, None),  # 51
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
