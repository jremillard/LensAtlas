"""Zoom projector lens 15.11 to 17.97 mm F/1.95, embodiment 12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 15
EPD = 0.76  # no value depends on it

POSITIONS = {  # d6, d12, d21, d24
    1: (18.15, 2.8, 2.37, 0.5),
    2: (11.65, 4.61, 3.01, 4.56),
    3: (5.14, 7.12, 2.94, 8.62),
}


def rows(d6, d12, d21, d24):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (147.162, 4.0, 1.81185),  # 1
        (628.24, 0.1, None),
        (75.405, 2.5, 1.48898),
        (30.076, 7.07, None),
        (127.881, 2.5, 1.48898),  # 5
        (37.514, d6, None),
        (91.075, 2.0, 1.77582),
        (42.131, 30.9, None),
        (726.724, 2.5, 1.81028),
        (-837.17, 11.14, None),  # 10
        (51.105, 2.5, 1.70384),
        (-166.299, d12, None),
        (82.296, 1.5, 1.78968),
        (17.67, 4.28, None),
        (54.339, 2.5, 1.81028),  # 15
        (1381.022, 20.06, None),
        (-1313.376, 4.54, 1.78968),
        (-29.086, 0.15, None),
        (-67.76, 1.5, 1.81028),
        (26.243, 4.6, 1.72305),  # 20
        (141.343, d21, None),
        (-232.677, 1.4, 1.70384),
        (36.413, 6.5, 1.48898),
        (-35.531, d24, None),
        (54.29, 4.0, 1.72305),  # 25
        (-208.648, 2.0, None),
        (0.0, 40.0, 1.74753),
        (0.0, 25.0, 1.74753),
        (0.0, 6.980843, None),  # 29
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
