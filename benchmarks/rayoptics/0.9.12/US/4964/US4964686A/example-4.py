"""Viewfinder, angular magnification 0.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (33.142, 2.0, 1.49171),  # 1
    (-9.632, 9.43, None),
    (7.799, 4.28, 1.49171),
    (0.0, 30.49, None),
    (20.766, 2.43, 1.6968),  # 5
    (-7.369, 0.15, None),
    (-6.828, 0.72, 1.58347),
    (-45.349, 31.19, None),
    (10.627, 3.2, 1.49171),
    (0.0, 24.86, None),  # 10
    (0.0, 1.5, 1.49171),
    (-20.0, 0.15, None),
    (20.0, 1.5, 1.49171),
    (0.0, 16.0, None),
    (0.0, 0.0, None),  # 15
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
out["fp"] = focal_length(build(ROWS[4:6]))
out["fn"] = focal_length(build(ROWS[6:8]))
print(json.dumps(out))
