"""Zoom lens, 8 elements, 36 to 68 mm, f/3.95 to 7.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (10.22, 10.256899),
    2: (6.22, 21.951548),
    3: (3.5, 36.975413),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (16.304, 2.05, 1.56732),  # 1
        (29.817, 1.42, None),
        (-14.649, 0.8, 1.7725),
        (-43.118, 3.04, None),
        (-199.446, 0.8, 1.883),  # 5
        (13.679, 3.07, 1.5168),
        (-18.21, 0.2, None),
        (21.743, 2.84, 1.48749),
        (-16.871, d9, None),
        (35.44, 3.87, 1.6727),  # 10
        (-21.076, 0.46, None),
        (-27.766, 1.2, 1.883),
        (45.236, 3.98, None),
        (-12.175, 1.3, 1.8042),
        (-75.313, d15, None),  # 15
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
