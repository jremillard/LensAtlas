"""Camera lens, 6 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.051  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.628, 0.066, 1.7859),  # 1
    (5.287, 0.002, None),
    (0.374, 0.055, 1.7859),
    (0.556, 0.026, None),
    (1.103, 0.031, 1.7847),  # 5
    (0.298, 0.181, None),
    (-0.31, 0.046, 1.68893),
    (-0.694, 0.074, 1.7859),
    (-0.423, 0.002, None),
    (-15.576, 0.04, 1.6968),  # 10
    (-0.693, 0.7669502, None),  # 11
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
out["f12"] = focal_length(build(ROWS[0:4]))
print(json.dumps(out))
