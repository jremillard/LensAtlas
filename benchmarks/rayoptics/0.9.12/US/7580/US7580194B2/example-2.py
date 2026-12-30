"""Zoom projection lens, 9 elements, 19.85 to 23.78 mm, f/2.6 to 2.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.99  # no value depends on it

POSITIONS = {  # d8, d19, d22
    1: (11.5163, 22.65, 0.07445002),
    2: (3.8665, 25.6352, 0.06015353),
}


def rows(d8, d19, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (59.616, 3.729, 1.7443),  # 1
        (193.967, 0.15, None),
        (50.663, 1.5, 1.5341),
        (15.025, 8.959, None),
        (-95.706, 1.5, 1.5255),  # 5
        (25.238, 5.165, None),
        (24.634, 3.171, 1.6204),
        (46.23, d8, None),
        (60.737, 3.378, 1.6204),
        (-70.331, 0.15, None),  # 10
        (20.058, 3.373, 1.6204),
        (68.583, 7.618, None),
        (0.0, 1.043, None),
        (-23.911, 2.13, 1.7552),
        (26.524, 0.731, None),  # 15
        (-241.965, 4.271, 1.6814),
        (-20.977, 0.15, None),
        (32.984, 2.915, 1.6332),
        (-49.181, d19, None),
        (0.0, 1.05, 1.5069),  # 20
        (0.0, 1.85, None),
        (0.0, d22, None),  # 22
    ]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_1_8"] = focal_length(build(table[0:8]))
out["f_9_19"] = focal_length(build(table[8:19]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
