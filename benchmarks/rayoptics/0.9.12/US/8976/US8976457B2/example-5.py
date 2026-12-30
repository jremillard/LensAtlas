"""Projection zoom lens, 17 elements, 57.405 to 42.117 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d14, d18, d20, d41
    1: (60.674, 17.684, 1.795, 97.0, 0.634),
    2: (64.604, 60.755, 1.291, 50.503, 0.152),
    3: (68.809, 102.569, 2.775, 3.0, 0.184),
}


def rows(d9, d14, d18, d20, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.0, None),  # 1
        (176.773, 9.986, 1.5168),
        (1583.005, 0.5, None),
        (138.109, 6.004, 1.48749),
        (69.744, 13.917, None),  # 5
        (351.846, 5.038, 1.59282),
        (81.941, 15.429, None),
        (-173.448, 4.441, 1.59282),
        (127.593, d9, None),
        (947.679, 6.478, 1.80518),  # 10
        (129.764, 2.308, None),
        (136.031, 13.342, 1.70154),
        (-137.987, 17.95, None),
        (0.0, d14, None),
        (-100.796, 5.752, 1.7433),  # 15
        (230.727, 2.91, None),
        (328.559, 9.787, 1.59282),
        (-129.239, d18, None),
        (237.513, 11.233, 1.48749),
        (-118.837, d20, None),  # 20
        (0.0, 4.198, None),
        (-282.255, 3.227, 1.48749),
        (88.012, 16.505, None),
        (103.72, 6.816, 1.883),
        (-515.326, 58.237, None),  # 25
        (-70.784, 3.794, 1.883),
        (143.434, 10.662, None),
        (363.661, 6.817, 1.43875),
        (-109.954, 0.7, None),
        (227.443, 11.854, 1.43875),  # 30
        (-70.491, 0.7, None),
        (228.703, 3.815, 1.883),
        (79.235, 2.838, None),
        (88.427, 9.784, 1.43875),
        (-358.194, 0.7, None),  # 35
        (116.858, 8.772, 1.497),
        (-278.858, 19.0, None),
        (0.0, 116.5, 1.5168),
        (0.0, 5.0, None),
        (0.0, 3.0, 1.48749),  # 40
        (0.0, d41, None),  # 41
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
