"""Zoom lens of a hybrid camera with a beam splitter for its viewfinder, f = 3.4 to 7.4 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 5
EPD = 0.17  # no value depends on it

POSITIONS = {  # d2, d4
    1: (14.284, 0.3),
    2: (11.65, 1.264),
    3: (10.218, 2.043),
    4: (8.01, 3.684),
    5: (6.563, 5.229),
    6: (5.385, 7.002),
}


def rows(d2, d4):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (20.4791, 0.75, 1.88815),  # 1
        (6.6466, d2, None),
        (13.2967, 1.833, 1.83945),
        (-19.1063, d4, None),
        (0.0, 3.24, None),  # 5
        (0.0, 0.5, 1.51872),
        (0.0, 3.637, None),
        (0.0, 0.075, 1.6655),
        (0.0, 0.7029, None),
        (5.777, 2.5168, 1.88815),  # 10
        (-6.71, 0.3, None),
        (-4.789, 0.81, 1.85504),
        (-46.715, 0.446, None),
        (0.0, 0.5, 1.51354),
        (0.0, 0.425, 1.53123),  # 15
        (0.0, 0.03, None),  # 16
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
out["front_1_to_2"] = focal_length(build(table[0:2]))
out["front_3_to_4"] = focal_length(build(table[2:4]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
out["lens_3"] = None  # this program cannot calculate it
out["lens_4"] = None  # this program cannot calculate it
print(json.dumps(out))
