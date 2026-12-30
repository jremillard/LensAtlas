"""Projection zoom lens, 17 elements, 57.389 to 42.104 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d14, d18, d20, d41
    1: (44.785, 1.006, 12.066, 84.787, 0.86),
    2: (44.671, 44.725, 9.176, 44.072, 0.451),
    3: (45.996, 84.59, 9.058, 3.0, 0.197),
}


def rows(d9, d14, d18, d20, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.0, None),  # 1
        (236.172, 7.626, 1.58913),
        (2480.774, 2.0, None),
        (163.614, 8.265, 1.58913),
        (74.062, 15.406, None),  # 5
        (3431.827, 4.845, 1.497),
        (84.443, 15.148, None),
        (-162.506, 4.31, 1.497),
        (128.46, d9, None),
        (-284.938, 6.238, 1.64769),  # 10
        (150.288, 2.443, None),
        (163.275, 15.731, 1.7433),
        (-120.982, 62.049, None),
        (0.0, d14, None),
        (296.527, 10.137, 1.497),  # 15
        (-92.719, 2.308, None),
        (-88.995, 4.197, 1.72916),
        (-5424.759, d18, None),
        (868.402, 7.533, 1.497),
        (-118.132, d20, None),  # 20
        (0.0, 4.786, None),
        (-183.451, 3.172, 1.497),
        (79.233, 1.841, None),
        (77.069, 6.678, 1.8061),
        (-45310.376, 64.697, None),  # 25
        (-57.515, 2.828, 1.883),
        (187.627, 3.074, None),
        (367.909, 7.816, 1.497),
        (-83.115, 0.7, None),
        (192.511, 12.312, 1.497),  # 30
        (-72.475, 0.7, None),
        (160.949, 3.896, 1.883),
        (83.474, 3.484, None),
        (103.483, 8.86, 1.497),
        (-363.955, 0.7, None),  # 35
        (136.216, 7.016, 1.497),
        (-519.656, 19.0, None),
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
