"""Telescope for image-stabilized binoculars. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (75.78, 7.0, 1.516797),  # 1
    (-48.65, 2.0, 1.581437),
    (-153.19, 21.87, None),
    (-141.4, 2.0, 1.516797),
    (325.05, 29.05, None),  # 5
    (0.0, 37.18, 1.620037),
    (0.0, 0.8, None),
    (0.0, 58.58, 1.56883),
    (0.0, 54.37, None),
    (0.0, 4.89, None),  # 10
    (-55.65, 1.6, 1.784713),
    (32.76, 3.0, None),
    (0.0, 5.5, 1.620407),
    (-26.14, 0.4, None),
    (43.42, 5.7, 1.6968),  # 15
    (-43.42, 0.4, None),
    (24.76, 8.5, 1.6968),
    (-24.76, 1.6, 1.784713),
    (0.0, 0.0, None),  # 19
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
out["fo"] = focal_length(build(ROWS[0:9]))
out["fo1"] = focal_length(build(ROWS[0:3]))
out["bf_objective"] = None  # this program cannot calculate it
print(json.dumps(out))
