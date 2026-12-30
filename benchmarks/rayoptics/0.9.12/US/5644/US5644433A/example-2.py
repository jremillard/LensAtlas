"""Zoom lens, 9 elements, 3.663 to 13.938 mm, f/2.36 to 5.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.18  # no value depends on it

POSITIONS = {  # d2, d10, d17, d21
    1: (6.62, 23.636, 1.779, 3.651672),
    2: (2.877, 7.445, 21.713, 3.699098),
}


def rows(d2, d10, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (100.0, 2.2, 1.492),  # 1
        (124.0, d2, None),
        (61.444, 2.5, 1.847),
        (-61.444, 0.15, None),
        (94.052, 0.7, 1.773),  # 5
        (10.713, 2.2, None),
        (-35.234, 0.7, 1.755),
        (11.98, 0.45, None),
        (18.255, 1.77, 1.847),
        (75.7, d10, None),  # 10
        (0.0, 0.9, None),
        (6.946, 3.23, 1.804),
        (-46.406, 0.459, None),
        (-11.751, 2.16, 1.755),
        (6.417, 0.451, None),  # 15
        (14.679, 2.24, 1.835),
        (-14.679, d17, None),
        (13.783, 1.83, 1.517),
        (-27.447, 0.599652, None),
        (0.0, 3.7, 1.517),  # 20
        (0.0, d21, None),  # 21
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
