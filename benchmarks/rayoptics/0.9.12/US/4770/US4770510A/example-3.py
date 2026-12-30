"""Zoom lens, 14 elements, 1 to 5.6 mm, f/1.2 to 1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.13663, 2.08, 0.3077, 0.563921),
    2: (2.07658, 0.33469, 0.11283, 0.564975),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (6.81, 0.129, 1.80518),  # 1
        (3.265, 0.688, 1.51633),
        (-13.929, 0.016, None),
        (2.877, 0.494, 1.60311),
        (16.142, d5, None),  # 5
        (8.829, 0.086, 1.6968),
        (1.249, 0.371, None),
        (-1.617, 0.086, 1.6968),
        (1.647, 0.311, 1.84666),
        (19.562, d10, None),  # 10
        (-2.936, 0.086, 1.713),
        (-38.498, d12, None),
        (21.969, 0.483, 1.6968),
        (-2.181, 0.107, None),
        (0.0, 0.215, None),  # 15
        (3.638, 0.376, 1.63854),
        (-7.639, 0.178, None),
        (-2.457, 0.107, 1.80518),
        (-7.876, 0.016, None),
        (2.999, 0.301, 1.60311),  # 20
        (18.488, 1.393, None),
        (4.95, 0.086, 1.80518),
        (1.791, 0.132, None),
        (5.712, 0.333, 1.51633),
        (-2.317, 0.016, None),  # 25
        (2.083, 0.311, 1.51633),
        (-12.419, 0.43, None),
        (0.0, 0.591, 1.51633),
        (0.0, d29, None),  # 29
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
