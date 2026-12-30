"""Zoom lens, 15 elements, 1 to 7.609 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d11, d14, d32
    1: (0.252, 5.068, 0.283, 1.234143),
    2: (3.683, 1.207, 0.712, 1.234622),
    3: (4.927, 0.393, 0.283, 1.234712),
}


def rows(d6, d11, d14, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (16.416, 0.39, 1.80518),  # 1
        (6.429, 0.425, None),
        (6.874, 1.508, 1.60311),
        (-15.622, 0.013, None),
        (5.451, 0.78, 1.6935),  # 5
        (9.716, d6, None),
        (6.002, 0.13, 1.713),
        (1.894, 0.65, None),
        (-2.531, 0.13, 1.66672),
        (2.308, 0.448, 1.80518),  # 10
        (41.498, d11, None),
        (-2.986, 0.13, 1.62299),
        (5.767, 0.247, 1.80518),
        (25.004, d14, None),
        (-12.019, 0.325, 1.60311),  # 15
        (-3.274, 0.013, None),
        (11.249, 0.325, 1.60311),
        (-8.116, 0.13, None),
        (0.0, 1.43, 1.51633),
        (0.0, 0.78, None),  # 20
        (2.347, 0.65, 1.60311),
        (-7.689, 0.105, None),
        (-3.919, 0.131, 1.80518),
        (5.936, 1.32, None),
        (7.076, 0.516, 1.62374),  # 25
        (-2.974, 0.085, None),
        (3.487, 0.352, 1.62374),
        (-12.721, 0.153, None),
        (-2.885, 0.13, 1.80518),
        (-15.663, 0.163, None),  # 30
        (0.0, 0.884, 1.63854),
        (0.0, d32, None),  # 32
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
