"""Camera lens, 9 elements, 28.7 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (38.387, 2.435, 1.5168),  # 1
    (18.755, 8.5083, None),
    (-119.389, 7.167, 1.7995),
    (-52.877, 4.0, None),
    (18.178, 2.18, 1.5831),  # 5
    (12.456, 9.369, None),
    (49.0379, 2.159, 1.8306),
    (-123.776, 2.581, None),
    (-22.141, 6.0, 1.747),
    (-109.562, 5.774, 1.762),  # 10
    (-21.131, 0.135, None),
    (55.725, 2.454, 1.8467),
    (26.386, 2.239, None),
    (76.751, 6.0, 1.8042),
    (-22.374, 1.5, 1.8052),  # 15
    (-54.363, 39.07668, None),  # 16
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
out["f_a"] = focal_length(build(ROWS[0:4]))
print(json.dumps(out))
