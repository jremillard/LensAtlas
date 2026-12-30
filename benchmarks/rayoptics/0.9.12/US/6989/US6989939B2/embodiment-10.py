"""Zoom projector lens 15.09 to 17.97 mm F/1.97, embodiment 10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 15
EPD = 0.75  # no value depends on it

POSITIONS = {  # d6, d12, d21, d26
    1: (19.23, 2.79, 1.93, 0.5),
    2: (12.44, 4.6, 3.06, 4.35),
    3: (5.64, 7.64, 2.96, 8.21),
}


def rows(d6, d12, d21, d26):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (118.138, 4.0, 1.81185),  # 1
        (379.689, 0.1, None),
        (63.562, 2.5, 1.48898),
        (29.666, 7.82, None),
        (120.033, 2.5, 1.48898),  # 5
        (34.869, d6, None),
        (89.046, 2.0, 1.77582),
        (43.255, 32.17, None),
        (559.238, 1.5, 1.81028),
        (1216.286, 3.23, None),  # 10
        (41.462, 2.5, 1.70384),
        (-271.281, d12, None),
        (173.792, 1.5, 1.78968),
        (17.073, 4.28, None),
        (58.915, 2.5, 1.81028),  # 15
        (-423.087, 18.58, None),
        (-126.426, 4.47, 1.78968),
        (-25.063, 0.15, None),
        (-67.485, 4.5, 1.72305),
        (-20.662, 1.5, 1.81028),  # 20
        (179.796, d21, None),
        (-1206.535, 1.4, 1.70384),
        (35.493, 6.5, 1.48898),
        (-47.582, 0.15, None),
        (1122.511, 2.5, 1.72305),  # 25
        (-270.824, d26, None),
        (60.033, 4.0, 1.69948),
        (-124.095, 2.0, None),
        (0.0, 40.0, 1.74753),
        (0.0, 25.0, 1.74753),  # 30
        (0.0, 6.984374, None),  # 31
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
