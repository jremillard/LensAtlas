"""Zoom lens, 16 elements, 52.5 to 202.56 mm, f/2.85 to 3.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d17, d23, d32, d34
    1: (12.058, 1.08, 25.469, 1.0, 30.765, 0.997127),
    2: (56.76, 3.436, 16.37, 5.909, 30.956, 4.996205),
    3: (77.751, 3.693, 1.0, 1.0, 55.233, 0.994582),
}


def rows(d6, d10, d17, d23, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (197.433, 4.5, 1.84666),  # 1
        (134.91, 0.5, None),
        (113.296, 7.8, 1.497),
        (-636.535, 0.1, None),
        (109.529, 5.9, 1.497),  # 5
        (200.696, d6, None),
        (52.442, 2.88, 1.84666),
        (41.772, 0.78, None),
        (46.434, 7.82, 1.51633),
        (2198.854, d10, None),  # 10
        (-2807.034, 2.22, 1.883),
        (33.949, 3.475, None),
        (-57.293, 2.0, 1.48749),
        (32.774, 5.55, 1.84666),
        (-212.446, 2.274, None),  # 15
        (-35.934, 2.0, 1.7725),
        (-31419.28, d17, None),
        (325.474, 4.12, 1.6968),
        (-65.813, 0.123, None),
        (652.873, 2.66, 1.8061),  # 20
        (54.501, 0.4, None),
        (53.14, 6.5, 1.497),
        (-53.14, d23, None),
        (0.0, 1.29, None),
        (32.667, 6.32, 1.497),  # 25
        (-476.751, 1.31, None),
        (-68.377, 2.62, 1.64769),
        (120.985, 26.966, None),
        (141.279, 5.01, 1.6516),
        (-50.112, 12.344, None),  # 30
        (-28.15, 1.88, 1.83481),
        (-48.734, d32, None),
        (0.0, 4.0, 1.51633),
        (0.0, d34, None),  # 34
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
