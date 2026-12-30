"""Zoom lens, 8 elements, 36 to 68 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15
    1: (27.29, 45.603707),
    2: (11.462, 55.016118),
    3: (0.689, 67.115978),
}


def rows(d6, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (36.381, 1.85, 1.72),  # 1
        (18.185, 8.15, None),
        (-118.308, 1.3, 1.72),
        (53.83, 0.45, None),
        (30.777, 3.95, 1.75692),  # 5
        (158.841, d6, None),
        (55.458, 2.65, 1.6228),
        (-96.637, 0.1, None),
        (20.948, 4.3, 1.6516),
        (-91.379, 1.15, 1.64831),  # 10
        (74.715, 3.3, None),
        (-68.527, 2.95, 1.72825),
        (20.167, 2.55, None),
        (156.718, 2.75, 1.64831),
        (-27.568, d15, None),  # 15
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
