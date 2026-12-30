"""Zoom lens, 25 elements, 9.85 to 398.98 mm, f/2.07 to 3.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 24
EPD = 0.49  # no value depends on it

POSITIONS = {  # d10, d18, d23, d48
    1: (0.999, 133.098, 6.268, 18.26371),
    2: (132.433, 6.624, 1.308, 18.254154),
}


def rows(d10, d18, d23, d48):
    """Surfaces 1 to 48: radius (0 is flat), thickness, index."""
    return [
        (466.154, 3.0, 1.80922),  # 1
        (142.349, 1.423, None),
        (143.037, 14.101, 1.43497),
        (-1016.951, 11.143, None),
        (170.767, 7.718, 1.43986),  # 5
        (708.044, 0.12, None),
        (167.22, 7.393, 1.43986),
        (632.765, 0.12, None),
        (152.137, 7.876, 1.49846),
        (622.585, d10, None),  # 10
        (192.828, 1.2, 1.88814),
        (21.008, 7.515, None),
        (-57.711, 5.418, 1.81643),
        (-21.209, 1.175, 1.8081),
        (121.398, 0.12, None),  # 15
        (44.37, 5.61, 1.71414),
        (-69.466, 1.172, 1.88814),
        (-461.94, d18, None),
        (-48.646, 5.976, 1.85495),
        (-28.56, 1.2, 1.73234),  # 20
        (-109.336, 1.318, None),
        (-51.138, 1.2, 1.73234),
        (-444.387, d23, None),
        (0.0, 2.071, None),
        (-350.676, 4.577, 1.54611),  # 25
        (-53.31, 0.12, None),
        (131.35, 8.171, 1.43497),
        (-77.034, 0.656, None),
        (148.387, 4.042, 1.70346),
        (-162.732, 1.996, None),  # 30
        (100.768, 5.968, 1.49846),
        (-66.13, 1.27, 1.81265),
        (-200.878, 4.825, None),
        (-86.068, 1.2, 1.88814),
        (175.42, 42.559, None),  # 35
        (85.523, 5.42, 1.75296),
        (-97.411, 0.961, None),
        (50.073, 6.29, 1.88985),
        (-92.957, 1.2, 1.86763),
        (21.785, 1.0, None),  # 40
        (22.04, 10.666, 1.45145),
        (-24.909, 1.718, 1.88599),
        (83.628, 1.106, None),
        (65.925, 7.04, 1.45167),
        (-27.708, 0.0, None),  # 45
        (0.0, 33.0, 1.6117),
        (0.0, 13.2, 1.51825),
        (0.0, d48, None),  # 48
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
