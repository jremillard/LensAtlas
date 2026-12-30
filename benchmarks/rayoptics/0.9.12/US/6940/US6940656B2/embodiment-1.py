"""Zoom lens, 27 elements, 9.35 to 902.28 mm, f/1.85 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 30
EPD = 0.47  # no value depends on it

POSITIONS = {  # d10, d20, d29, d51
    1: (2.821, 313.968, 4.66, 19.961284),
    2: (198.528, 6.617, 116.304, 19.831925),
}


def rows(d10, d20, d29, d51):
    """Surfaces 1 to 51: radius (0 is flat), thickness, index."""
    return [
        (-4912.124, 4.4, 1.80399),  # 1
        (299.435, 1.626, None),
        (297.782, 32.29, 1.43497),
        (-399.929, 27.5, None),
        (306.113, 17.553, 1.43497),  # 5
        (22096.994, 0.25, None),
        (220.084, 18.123, 1.43497),
        (800.361, 0.25, None),
        (251.006, 13.9, 1.43986),
        (672.412, d10, None),  # 10
        (2284.957, 2.1, 1.88813),
        (64.827, 6.885, None),
        (-181.423, 2.05, 1.82016),
        (138.032, 4.603, None),
        (-116.419, 2.02, 1.72056),  # 15
        (58.867, 6.96, 1.855),
        (214.852, 0.2, None),
        (114.248, 9.359, 1.81643),
        (-93.849, 2.0, 1.80399),
        (122.89, d20, None),  # 20
        (-366.827, 5.686, 1.57098),
        (-135.29, 0.2, None),
        (398.667, 2.3, 1.855),
        (119.92, 14.565, 1.49846),
        (-174.19, 0.2, None),  # 25
        (139.073, 9.424, 1.43986),
        (-656.674, 3.5, None),
        (172.076, 10.234, 1.43986),
        (-260.402, d29, None),
        (0.0, 9.5, None),  # 30
        (-66.487, 1.7, 1.75844),
        (58.115, 9.8, 1.81265),
        (-78.213, 1.7, 1.80644),
        (245.168, 20.36, None),
        (-76.6, 6.14, 1.51825),  # 35
        (-64.918, 11.7, None),
        (84.826, 6.55, 1.48915),
        (-144.892, 2.5, None),
        (279.146, 2.5, 1.89334),
        (43.884, 2.3, None),  # 40
        (43.996, 11.11, 1.51825),
        (-150.7, 2.5, None),
        (309.838, 2.5, 1.83931),
        (46.404, 14.4, 1.48915),
        (-88.251, 0.2, None),  # 45
        (80.495, 2.0, 1.83946),
        (39.005, 8.6, 1.52032),
        (-129.022, 0.0, None),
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
