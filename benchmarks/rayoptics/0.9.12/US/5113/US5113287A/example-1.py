"""Zoom lens, 9 elements, 39 to 83 mm, f/3.2 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d17
    1: (14.34, 7.264728),
    2: (3.76, 49.261766),
}


def rows(d9, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (20.88, 2.16, 1.68893),  # 1
        (52.26, 1.92, None),
        (-19.53, 5.0, 1.834),
        (19.53, 3.1, 1.51633),
        (-38.66, 0.4, None),  # 5
        (82.89, 2.67, 1.58913),
        (-23.9, 0.15, None),
        (195.42, 2.3, 1.58913),
        (-32.86, d9, None),
        (-38.9, 2.43, 1.68893),  # 10
        (-20.89, 3.9, None),
        (-18.66, 1.58, 1.713),
        (-83.12, 2.35, None),
        (-21.99, 1.3, 1.713),
        (-46.96, 0.56, None),  # 15
        (-37.0, 1.3, 1.62299),
        (-66.4, d17, None),  # 17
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
