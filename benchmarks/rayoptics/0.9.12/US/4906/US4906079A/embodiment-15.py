"""Zoom lens, 10 elements, 9.321 to 26.105 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.47  # no value depends on it

POSITIONS = {  # d4, d8, d10, d27
    1: (0.6, 0.679, 17.02, 0.2343492),
    2: (9.523, 1.271, 7.505, 0.2341633),
    3: (16.967, 0.5, 0.832, 0.2339955),
}


def rows(d4, d8, d10, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (24.459, 1.7, 1.84666),  # 1
        (18.9005, 0.8, None),
        (20.8238, 6.3, 1.6968),
        (260.4979, d4, None),
        (53.1445, 0.9, 1.6968),  # 5
        (8.5206, 3.8, None),
        (-29.2964, 1.0, 1.6968),
        (33.885, d8, None),
        (18.0053, 2.3, 1.84666),
        (238.1386, d10, None),  # 10
        (0.0, 2.0, None),
        (127.2469, 6.8044, 1.834),
        (-39.6419, 0.15, None),
        (30.0401, 2.4, 1.6968),
        (-146.7701, 1.0, None),  # 15
        (-21.5018, 3.0, 1.84666),
        (23.6009, 1.9688, None),
        (-147.0434, 3.5, 1.6968),
        (-17.6852, 0.15, None),
        (23.0333, 5.3, 1.6968),  # 20
        (-31.5816, 1.0, None),
        (0.0, 12.0, 1.51633),
        (0.0, 0.3, None),
        (0.0, 6.0, 1.54771),
        (0.0, 2.5, None),  # 25
        (0.0, 1.0, 1.51633),
        (0.0, d27, None),  # 27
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
