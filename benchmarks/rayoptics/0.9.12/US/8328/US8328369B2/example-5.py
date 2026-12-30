"""Projection zoom lens, 16 elements, 1 to 1.33 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.05  # no value depends on it

POSITIONS = {  # d10, d15, d18, d21, d28, d33
    1: (0.632, 0.205, 1.827, 0.085, 0.012, -0.009022453),
    2: (0.564, 0.516, 1.349, 0.116, 0.215, -0.01112487),
    3: (0.486, 1.118, 0.386, 0.176, 0.595, -0.01652166),
}


def rows(d10, d15, d18, d21, d28, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (4.034, 0.949, 1.804),  # 1
        (9.431, 0.008, None),
        (3.997, 0.193, 1.713),
        (1.932, 0.636, None),
        (4.455, 0.147, 1.713),  # 5
        (2.012, 0.648, None),
        (-10.955, 0.128, 1.8052),
        (2.186, 0.567, None),
        (-4.684, 0.116, 1.497),
        (9.227, d10, None),  # 10
        (52.857, 0.409, 1.8052),
        (-5.153, 0.008, None),
        (4.611, 0.135, 1.8052),
        (2.38, 1.196, 1.6935),
        (-3.935, d15, None),  # 15
        (6.169, 0.668, 1.6034),
        (-2.662, 0.116, 1.804),
        (3.95, d18, None),
        (0.0, 0.271, None),
        (2.101, 0.696, 1.7234),  # 20
        (-9.739, d21, None),
        (1.469, 0.098, 1.6034),
        (1.144, 0.48, None),
        (-1.46, 0.19, 1.8052),
        (2.537, 0.371, 1.497),  # 25
        (-1.935, 0.271, None),
        (15.34, 0.299, 1.6204),
        (-2.858, d28, None),
        (2.498, 0.44, 1.6204),
        (-15.538, 0.775, None),  # 30
        (0.0, 1.211, 1.5163),
        (0.0, 0.116, 1.4875),
        (0.0, d33, None),  # 33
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
