"""Projector zoom lens, 11 elements, 48.1 to 72 mm, f/2.3 to 2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d13, d22
    1: (12.554, 13.021, 15.345, 17.50238),
    2: (7.167, 23.655, 10.1, 17.44947),
    3: (3.469, 34.393, 3.059, 17.40644),
}


def rows(d4, d10, d13, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (152.866, 2.0, 1.5168),  # 1
        (40.191, 8.2, None),
        (-49.693, 2.0, 1.48749),
        (179.593, d4, None),
        (-730.648, 5.0, 1.7725),  # 5
        (-65.073, 0.9, None),
        (54.348, 8.1, 1.7725),
        (-58.417, 2.0, 1.84666),
        (-172.569, 8.7, None),
        (0.0, d10, None),  # 10
        (-56.362, 2.0, 1.7995),
        (33.419, 5.2, 1.80518),
        (134.714, d13, None),
        (-133.987, 2.0, 1.84666),
        (73.412, 11.6, 1.48749),  # 15
        (-46.534, 0.2, None),
        (192.786, 8.8, 1.62299),
        (-86.048, 0.2, None),
        (77.227, 9.3, 1.62299),
        (-363.873, 0.0, None),  # 20
        (0.0, 44.0, 1.5168),
        (0.0, d22, None),  # 22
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
