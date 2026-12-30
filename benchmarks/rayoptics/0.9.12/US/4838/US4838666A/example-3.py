"""Zoom lens, 13 elements, 7.21 to 20.38 mm, f/1.8 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.36  # no value depends on it

POSITIONS = {  # d10, d22, d27
    1: (39.11, 1.2, 6.165875),
    2: (22.77, 8.98, 6.166555),
    3: (2.16, 36.73, 6.158994),
}


def rows(d10, d22, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (111.878, 4.5, 1.60311),  # 1
        (504.111, 0.15, None),
        (46.221, 2.5, 1.804),
        (16.601, 8.0, None),
        (-187.614, 3.0, 1.63636),  # 5
        (-37.179, 1.0, None),
        (-67.869, 1.5, 1.83481),
        (20.811, 2.5, None),
        (18.821, 3.28, 1.84666),
        (26.584, d10, None),  # 10
        (45.519, 3.0, 1.80518),
        (-1152.779, 0.8, None),
        (0.0, 1.2, None),
        (175.398, 7.0, 1.60311),
        (-48.169, 1.25, None),  # 15
        (-17.331, 2.09, 1.80518),
        (-25.206, 11.99, 1.62606),
        (-29.639, 0.15, None),
        (90.82, 1.41, 1.84666),
        (26.208, 3.75, None),  # 20
        (38.857, 5.0, 1.7725),
        (-38.857, d22, None),
        (29.614, 1.2, 1.80518),
        (16.028, 3.4, 1.51633),
        (-299.43, 16.0, None),  # 25
        (0.0, 5.4, 1.51633),
        (0.0, d27, None),  # 27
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
