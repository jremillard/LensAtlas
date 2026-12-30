"""Camera lens, 9 elements, 100 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d16
    1: (12.192, 1.472, 11.72571),
    2: (13.067, 0.597, 11.72571),
}


def rows(d6, d11, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (22.409, 1.813, 1.50032),  # 1
        (-52.905, 0.038, None),
        (21.406, 1.763, 1.50032),
        (-59.375, 0.388, None),
        (-45.0, 0.625, 1.7495),  # 5
        (55.968, d6, None),
        (-21.434, 0.813, 1.69895),
        (-8.861, 0.288, 1.5168),
        (60.284, 0.5, None),
        (-48.75, 0.375, 1.6968),  # 10
        (13.432, d11, None),
        (-20.75, 0.5, 1.51454),
        (-10.399, 28.067, None),
        (-19.068, 0.5, 1.5168),
        (-28.75, 0.375, 1.51118),  # 15
        (-18.584, d16, None),  # 16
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
out["f"] = focal_length(lens)
out["f_a"] = focal_length(build(table[0:6]))
out["f_b"] = focal_length(build(table[6:11]))
out["f_c"] = focal_length(build(table[11:16]))
print(json.dumps(out))
