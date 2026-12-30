"""Projection zoom lens, 24 to 31 mm, f/1.8, comparative example. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d10, d17, d26, d31
    1: (6.2601, 10.3603, 2.213, 1.31, 12.224),
    2: (2.859, 0.4289, 10.2669, 6.5895, 12.103),
}


def rows(d8, d10, d17, d26, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (70.057, 6.5, 1.8042),  # 1
        (262.785, 0.2, None),
        (42.319, 1.6, 1.7725),
        (23.943, 9.3, None),
        (-280.845, 1.5, 1.60311),  # 5
        (28.623, 7.7, None),
        (-59.999, 1.4, 1.497),
        (124.924, d8, None),
        (171.496, 5.0, 1.835),
        (-57.464, d10, None),  # 10
        (32.268, 8.4, 1.64769),
        (41.969, 17.5, None),
        (34.859, 4.8, 1.4565),
        (-52.047, 0.7, None),
        (-145.062, 3.7, 1.497),  # 15
        (-25.826, 1.0, 1.58913),
        (-121.754, d17, None),
        (46.146, 2.2, 1.71736),
        (25.405, 5.6, None),
        (-18.502, 1.0, 1.7552),  # 20
        (41.453, 9.1, 1.60311),
        (-31.914, 0.2, None),
        (-263.903, 5.5, 1.7725),
        (-43.67, 0.2, None),
        (51.494, 5.7, 1.60311),  # 25
        (211.276, d26, None),
        (83.49, 6.1, 1.78472),
        (-214.371, 0.8, None),
        (0.0, 25.0, 1.58913),
        (0.0, 3.0, 1.5168),  # 30
        (0.0, d31, None),  # 31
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
print(json.dumps(out))
