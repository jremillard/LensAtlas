"""Zoom lens, 14 elements, 0.301 to 2.232 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.015  # no value depends on it

POSITIONS = {  # d7, d12, d14, d26
    1: (0.034, 1.173, 0.019, 0.5364296),
    2: (0.826, 0.224, 0.175, 0.5370307),
    3: (1.117, 0.089, 0.02, 0.5377929),
}


def rows(d7, d12, d14, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (5.279, 0.084, 1.805),  # 1
        (1.67, 0.276, 1.62),
        (0.0, 0.004, None),
        (2.339, 0.109, 1.658),
        (4.292, 0.004, None),  # 5
        (1.597, 0.213, 1.658),
        (7.433, d7, None),
        (5.201, 0.038, 1.691),
        (0.439, 0.171, None),
        (-0.749, 0.038, 1.62),  # 10
        (0.638, 0.113, 1.805),
        (13.065, d12, None),
        (-0.727, 0.042, 1.784),
        (-1.845, d14, None),
        (1.173, 0.1, 1.691),  # 15
        (-1.462, 0.038, None),
        (0.0, 0.209, 1.517),
        (0.0, 0.159, None),
        (1.833, 0.088, 1.744),
        (-2.661, 0.021, None),  # 20
        (0.62, 0.1, 1.744),
        (0.0, 0.031, None),
        (-0.826, 0.292, 1.847),
        (0.481, 0.05, None),
        (1.481, 0.196, 1.735),  # 25
        (-0.479, d26, None),  # 26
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
