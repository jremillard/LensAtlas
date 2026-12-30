"""Zoom lens, 12 elements, 70 to 136 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d18, d24
    1: (60.36, 5.86, 76.69078),
    2: (23.56, 4.16, 100.3621),
    3: (1.08, 1.02, 130.6202),
}


def rows(d8, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (168.33, 8.0, 1.72916),  # 1
        (-782.774, 0.2, None),
        (2715.789, 3.0, 1.834),
        (43.959, 13.29, None),
        (-208.971, 2.8, 1.60311),  # 5
        (185.614, 5.49, None),
        (84.033, 6.5, 1.80518),
        (775.489, d8, None),
        (95.906, 6.2, 1.7725),
        (-216.111, 0.2, None),  # 10
        (51.461, 8.45, 1.713),
        (124.383, 7.0, None),
        (-176.03, 12.42, 1.80518),
        (44.197, 4.7, None),
        (-1124.508, 4.0, 1.6516),  # 15
        (-179.493, 0.2, None),
        (175.463, 5.0, 1.62041),
        (-76.901, d18, None),
        (-373.767, 4.0, 1.59551),
        (-71.425, 0.2, None),  # 20
        (-102.632, 2.0, 1.816),
        (66.416, 1.2, None),
        (90.267, 4.5, 1.804),
        (-374.321, d24, None),  # 24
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
