"""Zoom lens, 11 elements, 102.42 to 290.07 mm, f/5 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d21
    1: (12.204, 21.654, 48.492297),
    2: (35.84, 14.488, 54.387946),
    3: (55.25, 1.9, 66.451913),
}


def rows(d6, d11, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (139.347, 5.197, 1.58913),  # 1
        (-478.578, 0.15, None),
        (83.061, 1.9, 1.80518),
        (54.464, 0.07, None),
        (54.468, 6.7, 1.48749),  # 5
        (210.447, d6, None),
        (1178.073, 1.4, 1.757),
        (18.519, 5.156, 1.80518),
        (54.712, 2.874, None),
        (-53.204, 1.3, 1.816),  # 10
        (199.76, d11, None),
        (0.0, 0.7, None),
        (87.934, 3.808, 1.6516),
        (-71.389, 0.1, None),
        (36.318, 5.74, 1.48749),  # 15
        (-52.914, 1.3, 1.84666),
        (-1241.163, 45.164, None),
        (72.009, 2.412, 1.78472),
        (-341.737, 5.289, None),
        (-31.146, 1.2, 1.804),  # 20
        (-186.19, d21, None),  # 21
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
