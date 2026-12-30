"""Zoom lens, 9 elements, 26.3 to 9.2 mm, f/1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d9, d10, d18, d20
    1: (14.736, 1.9, 1.8, 3.0, 2.607482),
    2: (5.614, 11.021, 1.223, 3.577, 2.607686),
    3: (0.8, 15.836, 1.722, 3.078, 2.607474),
}


def rows(d4, d9, d10, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (27.495, 1.3, 1.80518),  # 1
        (17.599, 1.3, None),
        (19.3, 5.6, 1.691),
        (-139.004, d4, None),
        (18.486, 0.9, 1.7725),  # 5
        (10.17, 3.0, None),
        (-17.232, 0.9, 1.6935),
        (11.259, 2.6, 1.80518),
        (69.596, d9, None),
        (0.0, d10, None),  # 10
        (10.858, 3.1, 1.7725),
        (-117.81, 3.0, None),
        (-12.4, 3.5, 1.80518),
        (13.84, 0.9, None),
        (76.945, 2.9, 1.7725),  # 15
        (-13.904, 0.1, None),
        (13.793, 3.3, 1.7725),
        (-190.016, d18, None),
        (0.0, 8.6, 1.5168),
        (0.0, d20, None),  # 20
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
