"""Zoom lens, 9 elements, 3.79 to 14.3 mm, f/2.68 to 5.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.19  # no value depends on it

POSITIONS = {  # d2, d10, d17, d22
    1: (7.301, 21.956, 1.049, 0.0640188),
    2: (3.398, 6.763, 20.145, 0.01085502),
}


def rows(d2, d10, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (100.0, 2.2, 1.492),  # 1
        (124.0, d2, None),
        (25.87554, 2.353328, 1.847),
        (200.36274, 0.2, None),
        (28.98901, 0.7, 1.833895),  # 5
        (7.76657, 2.112891, None),
        (54.8695, 0.7, 1.817417),
        (7.58091, 0.605597, None),
        (7.52511, 2.192843, 1.847),
        (12.39245, d10, None),  # 10
        (0.0, 0.5, None),
        (6.58226, 3.600824, 1.807472),
        (-14.58019, 0.292686, None),
        (-8.40297, 4.474172, 1.755798),
        (4.90078, 1.428274, None),  # 15
        (9.54625, 1.695921, 1.831278),
        (-21.37144, d17, None),
        (8.94746, 1.688614, 1.516),
        (111.46536, 0.600074, None),
        (0.0, 3.9, 1.516),  # 20
        (0.0, 2.337806, None),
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
print(json.dumps(out))
