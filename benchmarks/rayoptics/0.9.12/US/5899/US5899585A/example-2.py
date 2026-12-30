"""Zoom lens, 10 elements, 28.98 to 77.24 mm, f/3.46 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d17, d21
    1: (33.01, 3.02, 37.895313),
    2: (11.68, 17.92, 37.881611),
    3: (1.32, 37.22, 37.832882),
}


def rows(d8, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (121.258, 2.7, 1.58913),  # 1
        (562.347, 0.15, None),
        (57.493, 1.5, 1.70154),
        (17.462, 9.7, None),
        (-68.048, 1.3, 1.60311),  # 5
        (53.454, 0.52, None),
        (31.165, 3.61, 1.76182),
        (122.647, d8, None),
        (32.461, 2.98, 1.63854),
        (-92.028, 1.01, None),  # 10
        (0.0, 0.2, None),
        (22.468, 2.28, 1.66672),
        (58.774, 1.0, None),
        (-122.788, 10.49, 1.78472),
        (17.495, 0.89, None),  # 15
        (33.488, 2.7, 1.58144),
        (-38.036, d17, None),
        (-65.881, 1.3, 1.65844),
        (83.201, 0.73, None),
        (407.244, 3.48, 1.54814),  # 20
        (-40.82, d21, None),  # 21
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
