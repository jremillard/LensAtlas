"""Zoom lens, 10 elements, 52.9 to 80.1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d16, d19
    1: (34.6194, 29.5067, 38.7),
    2: (20.15, 10.9499, 71.7),
    3: (4.9468, 10.0795, 87.8),
}


def rows(d8, d16, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (84.985, 10.2, 1.68893),  # 1
        (-363.927, 0.9, None),
        (-599.068, 1.9, 1.52944),
        (38.325, 8.5, None),
        (808.067, 1.9, 1.74443),  # 5
        (36.093, 7.5, None),
        (42.0, 4.9, 1.6223),
        (166.523, d8, None),
        (50.478, 2.85, 1.50032),
        (-104.125, 0.1, None),  # 10
        (23.244, 3.7, 1.50032),
        (117.891, 4.89, None),
        (-54.464, 1.9, 1.67163),
        (24.276, 6.0, None),
        (586.998, 6.1, 1.63854),  # 15
        (-28.238, d16, None),
        (-75.0, 1.5, 1.5168),
        (-217.0, 3.0, 1.6727),
        (-132.064, d19, None),  # 19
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
