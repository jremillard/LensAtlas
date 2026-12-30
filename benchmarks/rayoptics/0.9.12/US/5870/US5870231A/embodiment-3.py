"""Zoom lens, 13 elements, 9.222 to 71.4521 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 12
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d11, d18, d26
    1: (1.5, 37.6773, 5.2629, 4.740373),
    2: (23.1074, 16.0684, 1.768, 8.235153),
    3: (37.6773, 1.5, 5.0442, 4.951865),
}


def rows(d5, d11, d18, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (74.2473, 2.0, 1.81264),  # 1
        (45.4905, 7.2894, 1.57098),
        (-2463.4144, 0.1, None),
        (36.7241, 5.1376, 1.57098),
        (86.3143, d5, None),  # 5
        (104.0007, 1.2, 1.62033),
        (10.2555, 5.4554, None),
        (-23.9557, 1.2, 1.58566),
        (37.197, 0.15, None),
        (21.9251, 4.4365, 1.84281),  # 10
        (98.0712, d11, None),
        (0.0, 1.0, None),
        (41.5756, 10.0004, 1.4572),
        (-14.411, 1.4264, None),
        (-12.5427, 1.5, 1.68948),  # 15
        (-76.0016, 1.1979, None),
        (30.6349, 8.0033, 1.49845),
        (-37.393, d18, None),
        (39.4855, 5.5018, 1.57098),
        (-30.4322, 5.9407, None),  # 20
        (-15.23, 1.2, 1.68301),
        (-28.1317, 0.9736, None),
        (24.3513, 5.8476, 1.57098),
        (42.3088, 2.0, None),
        (0.0, 5.0, 1.51825),  # 25
        (0.0, d26, None),  # 26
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
