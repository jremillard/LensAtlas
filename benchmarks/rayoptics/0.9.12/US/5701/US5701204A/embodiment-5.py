"""Zoom lens, 15 elements, 103 to 388 mm, f/4.6 to 6.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d14, d18, d24
    1: (6.377, 47.254, 4.652, 43.462, 39.97675),
    2: (48.377, 28.632, 23.273, 29.116, 54.325575),
    3: (78.672, 11.93, 39.975, 1.567, 81.878399),
}


def rows(d6, d10, d14, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (147.745, 2.748, 1.80518),  # 1
        (94.235, 0.01, 1.514),
        (94.235, 7.999, 1.48749),
        (-357.606, 0.2, None),
        (110.773, 4.984, 1.48749),  # 5
        (440.921, d6, None),
        (-75.178, 1.422, 1.805),
        (36.179, 2.415, None),
        (41.029, 3.591, 1.78472),
        (696.903, d10, None),  # 10
        (-176.058, 1.592, 1.84666),
        (267.376, 2.57, None),
        (306.189, 5.287, 1.61772),
        (-44.918, d14, None),
        (44.941, 6.451, 1.5168),  # 15
        (-47.38, 0.01, 1.514),
        (-47.38, 1.368, 1.834),
        (-178.468, d18, None),
        (642.45, 1.17, 1.781),
        (40.221, 2.01, None),  # 20
        (127.407, 1.103, 1.7725),
        (35.214, 0.01, 1.514),
        (35.214, 3.203, 1.75),
        (111.59, d24, None),  # 24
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
