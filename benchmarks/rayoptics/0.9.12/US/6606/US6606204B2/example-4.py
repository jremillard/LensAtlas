"""Zoom lens, 14 elements, 51.63 to 108.42 mm, f/3.65 to 4.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d21, d24
    1: (52.9237, 3.2003, 60.029642),
    2: (2.9856, 40.1607, 71.751571),
}


def rows(d9, d21, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (65.2444, 3.0, 1.805),  # 1
        (39.5761, 9.1586, None),
        (94.8163, 3.0, 1.805),
        (44.3033, 11.2857, None),
        (-219.3904, 3.0, 1.72527),  # 5
        (101.3889, 4.9416, 1.805),
        (1040.431, 0.1, None),
        (59.4109, 5.2968, 1.80499),
        (125.1608, d9, None),
        (117.7123, 4.2594, 1.497),  # 10
        (-92.5017, 0.1, None),
        (36.3382, 7.3899, 1.805),
        (-86.1639, 8.2119, 1.805),
        (20.4156, 6.6634, 1.497),
        (-263.3374, 2.7, None),  # 15
        (0.0, 2.0, None),
        (-64.582, 3.1006, 1.71828),
        (-27.0318, 11.9856, 1.805),
        (59.5566, 1.2548, None),
        (-723.4867, 3.0531, 1.805),  # 20
        (-41.605, d21, None),
        (-32.8432, 2.0, 1.55795),
        (-139.9993, 6.7543, 1.73792),
        (-38.399, d24, None),  # 24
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
