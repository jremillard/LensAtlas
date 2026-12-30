"""Wide-angle lens with attachment, 10 elements, 27.105 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (78.609, 3.0, 1.8061),  # 1
    (23.594, 7.43, None),
    (74.332, 4.6, 1.8052),
    (-175.707, 2.0, 1.72),
    (37.399, 1.74, None),  # 5
    (24.504, 9.34, 1.5168),
    (-100.06, 1.0, None),
    (171.0, 2.5, 1.607),
    (13.603, 7.22, None),
    (26.71, 4.0, 1.72),  # 10
    (-246.68, 5.32, None),
    (44.448, 5.5, 1.617),
    (-26.718, 4.78, None),
    (-17.288, 1.5, 1.785),
    (51.1, 1.31, None),  # 15
    (-35.1, 2.46, 1.72),
    (-16.708, 0.2, None),
    (-81.42, 2.2, 1.762),
    (-27.96, 39.78484, None),  # 19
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
out["fg2"] = focal_length(build(ROWS[2:5]))
out["fg3"] = focal_length(build(ROWS[5:7]))
print(json.dumps(out))
