"""Zoom lens, 13 elements, 71.4 to 147 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d23
    1: (2.836, 25.14, 8.785, 52.182284),
    2: (19.05, 15.498, 2.213, 52.182915),
    3: (30.35, 1.664, 4.747, 52.182927),
}


def rows(d5, d10, d13, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (141.195, 2.0, 1.6727),  # 1
        (45.578, 6.5, 1.61272),
        (287.848, 0.1, None),
        (71.713, 4.0, 1.58913),
        (-974.528, d5, None),  # 5
        (-776.784, 3.8, 1.78472),
        (-39.912, 1.5, 1.6968),
        (59.749, 2.88, None),
        (-50.859, 1.5, 1.6968),
        (165.681, d10, None),  # 10
        (52.618, 1.5, 1.6727),
        (25.73, 5.2, 1.51823),
        (-101.761, d13, None),
        (42.825, 3.8, 1.51633),
        (256.174, 0.1, None),  # 15
        (26.65, 4.3, 1.51633),
        (47.901, 7.48, None),
        (267.21, 3.56, 1.7552),
        (24.809, 8.1, None),
        (41.372, 4.84, 1.60717),  # 20
        (-32.367, 4.61, None),
        (-24.809, 1.5, 1.63854),
        (-162.783, d23, None),  # 23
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
