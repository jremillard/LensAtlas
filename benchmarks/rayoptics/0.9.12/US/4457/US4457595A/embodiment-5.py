"""Telephoto lens, 11 elements, 98.6202 to 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d14, d19
    1: (14.2165, 3.3732, 18.1452, 33.38047),
    2: (15.9715, 3.7856, 15.3584, 34.00195),
    3: (20.1703, 4.6103, 9.7171, 34.62781),
}


def rows(d8, d11, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (71.1487, 7.4227, 1.60311),  # 1
        (-304.2733, 0.2021, None),
        (45.9101, 6.7216, 1.497),
        (232.0865, 3.0928, None),
        (-777.1552, 3.0928, 1.6398),  # 5
        (39.8462, 2.8863, None),
        (52.5987, 5.0309, 1.497),
        (573.854, d8, None),
        (-100.2201, 3.5876, 1.734),
        (-51.9273, 2.8866, 1.4645),  # 10
        (75.8864, d11, None),
        (670.3402, 3.5052, 1.68893),
        (-71.3273, 2.4742, 1.49831),
        (30.9974, d14, None),
        (76.0739, 3.0928, 1.7725),  # 15
        (-39.7415, 1.2372, None),
        (-36.8061, 1.2371, 1.60342),
        (28.3367, 3.0928, 1.6779),
        (-232.171, d19, None),  # 19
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
out["fg5"] = focal_length(build(table[8:11]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
