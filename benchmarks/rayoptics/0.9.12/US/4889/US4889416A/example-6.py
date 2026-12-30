"""Zoom lens, 11 elements, 20.32 to 30.536 mm, f/2.1 to 3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d21
    1: (29.029, 14.7244),
    2: (5.572, 19.72772),
}


def rows(d6, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (68.489, 1.5, 1.84666),  # 1
        (20.79, 4.513, None),
        (22.816, 3.22, 1.84666),
        (252.206, 0.613, None),
        (-133.762, 2.3, 1.7725),  # 5
        (39.685, d6, None),
        (603.718, 1.5, 1.84666),
        (46.8, 2.612, 1.7725),
        (-71.751, 0.371, None),
        (35.386, 2.189, 1.834),  # 10
        (86.982, 0.2, None),
        (15.871, 6.209, 1.804),
        (84.161, 1.72, None),
        (551.413, 1.4, 1.84666),
        (15.372, 2.032, None),  # 15
        (28.677, 1.4, 1.7552),
        (12.092, 2.858, None),
        (20.595, 3.196, 1.8061),
        (-26.817, 0.319, None),
        (-20.339, 2.0, 1.62004),  # 20
        (-54.761, d21, None),  # 21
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
