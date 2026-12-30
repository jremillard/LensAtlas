"""Magnifying endoscope objective, 9 elements, 1 to 1.47 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d9, d10, d13
    1: (0.748, 0.125, 0.102, 0.857),
    2: (0.199, 0.675, 0.777, 0.181),
}


def rows(d7, d9, d10, d13):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.305, 1.883),  # 1
        (0.915, 0.378, None),
        (0.0, 0.203, 1.7174),
        (0.0, 0.383, None),
        (0.0, 0.237, 1.883),  # 5
        (0.776, 0.733, 1.4388),
        (-1.203, d7, None),
        (2.788, 0.446, 1.497),
        (-1.256, d9, None),
        (0.0, d10, None),  # 10
        (0.0, 0.523, 1.7552),
        (-0.6, 0.203, 1.883),
        (2.604, d13, None),
        (1.413, 0.722, 1.5182),
        (0.0, 0.257, None),  # 15
        (2.778, 0.881, 1.4388),
        (-0.968, 0.271, 1.9229),
        (-2.404, 0.837, None),
        (0.0, 2.169, 1.5592),
        (0.0, 0.203, 1.5163),  # 20
        (0.0, 0.0, None),  # 21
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
