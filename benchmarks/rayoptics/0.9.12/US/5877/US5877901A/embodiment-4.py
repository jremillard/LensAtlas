"""Zoom lens, 10 elements, 1.92 to 3.11 mm, f/1.5 to 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.096  # no value depends on it

POSITIONS = {  # d5, d10, d21
    1: (18.97, 1.9, 0.001465),
    2: (11.94, 4.22, 0.002271),
    3: (6.34, 7.22, 0.001952),
}


def rows(d5, d10, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (98.123, 1.0, 1.7725),  # 1
        (8.995, 10.35, None),
        (-12.239, 1.93, 1.804),
        (9.073, 7.06, 1.74077),
        (-22.851, d5, None),  # 5
        (-34.24, 7.6, 1.70154),
        (-9.969, 1.21, 1.84666),
        (-17.364, 0.1, None),
        (21.921, 2.51, 1.7725),
        (-374.823, d10, None),  # 10
        (0.0, 0.5, 1.51633),
        (0.0, 1.9, None),
        (-15.278, 2.7, 1.84666),
        (10.546, 3.8, 1.64769),
        (-47.414, 0.1, None),  # 15
        (24.119, 4.72, 1.6968),
        (-18.574, 0.1, None),
        (10.045, 3.01, 1.7725),
        (19.703, 5.36, None),
        (0.0, 3.5, 1.49782),  # 20
        (0.0, d21, None),  # 21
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
