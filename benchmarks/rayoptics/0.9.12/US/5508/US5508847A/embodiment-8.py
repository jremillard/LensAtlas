"""Zoom lens, 13 elements, 76.5 to 292 mm, f/4.32 to 5.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d13, d19, d23
    1: (2.7195, 2.9937, 50.8448, 24.7594, 42.377726),
    2: (25.5358, 13.2937, 22.0377, 17.8495, 67.794265),
    3: (58.8423, 10.4787, 2.3511, 1.8495, 105.814438),
}


def rows(d5, d9, d13, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (505.495, 1.8, 1.80454),  # 1
        (84.945, 7.2, 1.49782),
        (-260.522, 0.4, None),
        (84.39, 5.9, 1.603),
        (-2033.468, d5, None),  # 5
        (-117.357, 1.7, 1.77279),
        (47.537, 2.0, None),
        (36.074, 4.6, 1.60342),
        (1195.267, d9, None),
        (-71.597, 1.5, 1.84042),  # 10
        (44.275, 1.0, None),
        (51.89, 4.2, 1.75692),
        (-123.012, d13, None),
        (82.496, 1.5, 1.62004),
        (48.373, 5.4, 1.5186),  # 15
        (-62.147, 0.2, None),
        (56.255, 5.8, 1.603),
        (-40.874, 1.4, 1.80384),
        (-386.775, d19, None),
        (2638.718, 2.3, 1.86074),  # 20
        (-89.45, 3.8, None),
        (-84.533, 1.5, 1.77279),
        (35.104, d23, None),  # 23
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
