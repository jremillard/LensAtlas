"""Camera lens, 13 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (256.3, 6.5, 1.6031),  # 1
    (121.6, 47.4, None),
    (253.9, 14.1, 1.741),
    (125.8, 57.4, None),
    (783.8, 22.9, 1.6258),  # 5
    (-430.9, 6.1, None),
    (211.3, 9.3, 1.816),
    (119.7, 16.4, None),
    (277.8, 8.1, 1.5473),
    (119.3, 43.2, 1.72),  # 10
    (-100.4, 12.6, 1.5613),
    (5113.5, 0.5, None),
    (89.6, 8.1, 1.6968),
    (47.6, 20.5, None),
    (0.0, 4.3, 1.5168),  # 15
    (0.0, 0.0, None),
    (455.8, 10.3, 1.8051),
    (-249.8, 9.9, None),
    (-834.6, 57.2, 1.4645),
    (-66.9, 0.5, None),  # 20
    (-201.9, 5.4, 1.8051),
    (157.9, 11.1, None),
    (-1167.6, 25.5, 1.4645),
    (-95.6, 0.5, None),
    (10629.3, 18.9, 1.6204),  # 25
    (-209.0, 197.8712, None),  # 26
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_a"] = focal_length(build(ROWS[0:6]))
print(json.dumps(out))
