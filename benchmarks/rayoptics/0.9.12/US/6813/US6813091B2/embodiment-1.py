"""Zoom lens, 8 elements, 1 to 2 mm, f/3.45 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d15, d17, d19
    1: (1.526, 0.541, 0.655, 0.126582),
    2: (0.96, 1.38, 0.37, 0.134939),
    3: (0.3, 2.0, 0.3, 0.23298),
}


def rows(d8, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (83.333, 0.18, 1.712995),  # 1
        (-7.791, 0.03, None),
        (3.184, 0.09, 1.719995),
        (0.815, 0.33, None),
        (-11.429, 0.08, 1.517417),  # 5
        (2.498, 0.03, None),
        (1.21, 0.22, 1.84666),
        (2.221, d8, None),
        (0.0, 0.12, None),
        (1.08, 0.43, 1.882997),  # 10
        (-2.316, 0.03, None),
        (-1.427, 0.2, 1.761821),
        (0.901, 0.05, None),
        (2.167, 0.38, 1.712995),
        (-1.951, d15, None),  # 15
        (3.15, 0.22, 1.696797),
        (-11.667, d17, None),
        (0.0, 0.37, 1.51633),
        (0.0, d19, None),  # 19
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
