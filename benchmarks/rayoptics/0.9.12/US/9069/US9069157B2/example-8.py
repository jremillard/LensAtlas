"""Projection zoom lens, 14 elements, 1 to 2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d9, d11, d16, d28
    1: (0.0313, 0.0697, 1.0325, 0.0424, 0.0001264064),
    2: (0.4681, 0.0755, 0.5525, 0.0798, 0.0001688954),
    3: (0.9827, 0.0959, 0.0585, 0.0389, 1.07847e-05),
}


def rows(d5, d9, d11, d16, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (2.9136, 0.0485, 1.8044),  # 1
        (1.063, 0.191, 1.62299),
        (8.7926, 0.0047, None),
        (1.1189, 0.1359, 1.48749),
        (2.5108, d5, None),  # 5
        (1.9667, 0.0391, 1.7432),
        (0.8441, 0.1113, None),
        (-1.6758, 0.0563, 1.56732),
        (0.7875, d9, None),
        (1.0196, 0.0833, 1.7552),  # 10
        (20.8192, d11, None),
        (1.0169, 0.0527, 1.72825),
        (0.6999, 0.1016, 1.48749),
        (-7.1886, 0.0047, None),
        (1.2725, 0.0765, 1.48749),  # 15
        (-2.2211, d16, None),
        (0.4715, 0.0807, 1.48749),
        (1.3951, 0.0631, None),
        (8.303, 0.0469, 1.72),
        (0.4845, 0.0383, None),  # 20
        (0.3912, 0.1215, 1.7495),
        (0.3292, 0.0939, None),
        (0.7339, 0.0391, 1.80518),
        (0.409, 0.0541, None),
        (0.4905, 0.0853, 1.713),  # 25
        (3.4295, 0.6713, None),
        (0.0, 0.0469, 1.50847),
        (0.0, d28, None),  # 28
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
