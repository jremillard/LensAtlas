"""Zoom lens, 11 elements, 39.5 to 101 mm, f/4.66 to 6.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d19, d23
    1: (3.668, 18.236, 10.011522),
    2: (11.581, 9.829, 28.687434),
    3: (16.102, 3.607, 58.652079),
}


def rows(d6, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (415.3053, 1.65, 1.834),  # 1
        (29.3553, 1.1, None),
        (38.9038, 3.48, 1.60311),
        (208.7133, 0.2, None),
        (27.144, 5.1985, 1.55963),  # 5
        (-94.8389, d6, None),
        (-33.8343, 1.6, 1.7725),
        (21.994, 0.76, None),
        (28.9672, 2.51, 1.80518),
        (-216.423, 8.2083, None),  # 10
        (0.0, 3.4987, None),
        (-264.1953, 2.764, 1.64769),
        (-37.384, 0.3, None),
        (33.3986, 3.9262, 1.61484),
        (-29.054, 1.06, None),  # 15
        (-21.2987, 1.539, 1.74),
        (28.9445, 0.8573, None),
        (41.9368, 4.2286, 1.60311),
        (-20.4237, d19, None),
        (-29.3671, 3.9353, 1.7847),  # 20
        (-17.6703, 1.6505, None),
        (-16.9018, 1.7821, 1.7725),
        (150.1884, d23, None),  # 23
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
