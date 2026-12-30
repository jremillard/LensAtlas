"""Video lens, 11 elements, 1 to 5.7 mm, f/2 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21
    1: (0.25, 1.66, 0.79, 0.6462505),
    2: (1.33, 0.58, 0.3, 1.135654),
    3: (1.79, 0.12, 0.79, 0.6511324),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (10.7657, 0.136, 1.80518),  # 1
        (2.8816, 0.5589, 1.60311),
        (-9.0104, 0.0302, None),
        (2.185, 0.3323, 1.804),
        (5.7055, d5, None),  # 5
        (34.3816, 0.0755, 1.883),
        (0.7569, 0.3323, None),
        (-1.1128, 0.0755, 1.51742),
        (1.1128, 0.2417, 1.80518),
        (-10.4031, d10, None),  # 10
        (0.0, 0.16, None),
        (1.9442, 0.3474, 1.60311),
        (-4.3883, d13, None),
        (7.4116, 0.0906, 1.84666),
        (1.6786, 0.0302, None),  # 15
        (2.0404, 0.3625, 1.51633),
        (-1.8139, 0.0302, None),
        (3.8459, 0.2719, 1.48749),
        (-151.0575, 0.7553, None),
        (0.0, 0.8459, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
