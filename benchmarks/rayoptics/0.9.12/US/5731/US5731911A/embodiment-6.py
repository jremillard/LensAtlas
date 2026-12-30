"""Reproduction lens, 8 elements, 143.7 to 134.6 mm, f/10.9 to 10.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d15, d17
    1: (2.0, 9.22, 45.9, 2.015662),
    2: (7.5, 9.09, 40.53, 1.966102),
}


def rows(d4, d7, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (20.02, 3.5, 1.6057),  # 1
        (-121.48, 2.2, 1.85),
        (22.62, 1.2, None),
        (0.0, d4, None),
        (21.26, 6.8, 1.5176),  # 5
        (-23.94, 2.5, 1.8467),
        (-51.83, d7, None),
        (37.67, 4.5, 1.5927),
        (-26.23, 0.9, None),
        (-21.07, 3.62, 1.85),  # 10
        (48.66, 22.0, None),
        (-17.08, 2.6, 1.7725),
        (-67.38, 4.6, None),
        (711.51, 6.87, 1.6734),
        (-47.56, d15, None),  # 15
        (0.0, 3.0, 1.5168),
        (0.0, d17, None),  # 17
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
