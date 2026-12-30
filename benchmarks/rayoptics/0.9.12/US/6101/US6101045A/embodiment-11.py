"""Zoom lens, 13 elements, 103.03 to 388.08 mm, f/4.6 to 6.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11, d15, d18, d23
    1: (1.781, 55.735, 4.742, 42.74, 30.835846),
    2: (45.208, 36.385, 24.092, 27.45, 46.127778),
    3: (74.076, 11.931, 48.546, 1.567, 72.021537),
}


def rows(d7, d11, d15, d18, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (180.745, 2.746, 1.7985),  # 1
        (104.321, 7.25, 1.51112),
        (-292.52, 0.2, None),
        (120.622, 4.983, 1.48749),
        (578.152, 5.0, None),  # 5
        (-431.624, 2.0, 1.744),
        (-609.184, d7, None),
        (-128.666, 1.423, 1.805),
        (31.62, 2.415, None),
        (37.473, 3.592, 1.78472),  # 10
        (868.855, d11, None),
        (-132.424, 1.593, 1.84666),
        (331.299, 2.574, None),
        (237.754, 5.289, 1.61772),
        (-45.344, d15, None),  # 15
        (52.512, 8.0, 1.5168),
        (-42.807, 1.371, 1.834),
        (-120.151, d18, None),
        (5621.451, 1.169, 1.805),
        (38.089, 2.0, None),  # 20
        (206.554, 1.097, 1.7725),
        (28.48, 3.207, 1.75),
        (147.65, d23, None),  # 23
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
