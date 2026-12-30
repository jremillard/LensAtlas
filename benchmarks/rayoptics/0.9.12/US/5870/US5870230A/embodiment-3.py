"""Zoom lens, 15 elements, 61.6 to 234 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d27
    1: (-2.254, 21.082, 42.279),
    2: (44.173, 10.462, 42.27925),
    3: (54.761, 1.262, 42.27336),
}


def rows(d6, d13, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (148.425, 2.064, 1.80518),  # 1
        (71.954, 6.191, 1.60311),
        (-392.957, 0.079, None),
        (88.647, 3.175, 1.49831),
        (1042.916, 3.175, None),  # 5
        (0.0, d6, None),
        (-1559.892, 2.381, 1.76182),
        (-42.91, 1.191, 1.834),
        (39.045, 2.246, None),
        (-35.06, 1.191, 1.7725),  # 10
        (27.813, 2.381, 1.84666),
        (-803.368, 1.254, None),
        (0.0, d13, None),
        (61.199, 3.969, 1.5168),
        (-36.132, 0.079, None),  # 15
        (36.148, 5.239, 1.48749),
        (-27.226, 1.572, 1.8061),
        (68.12, 0.079, None),
        (20.003, 2.318, 1.76182),
        (16.923, 4.199, 1.51633),  # 20
        (106.133, 21.241, None),
        (-75.629, 2.802, 1.56732),
        (-34.616, 2.215, None),
        (-13.74, 0.873, 1.7725),
        (-29.099, 6.723, None),  # 25
        (101.99, 3.0, 1.78472),
        (3859.961, d27, None),  # 27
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
