"""Angle finder, 9 elements, 250770 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-149.934, 1.6, 1.6968),  # 1
    (-22.05, 0.5, None),
    (48.0, 1.6, 1.6968),
    (-48.0, 4.91, None),
    (-12.358, 1.0, 1.7859),  # 5
    (43.987, 2.34, None),
    (-67.479, 3.0, 1.713),
    (-24.083, 0.5, None),
    (28.0, 5.0, 1.6968),
    (-16.5, 1.0, 1.69895),  # 10
    (67.106, 39.82, None),
    (0.0, 5.0, 1.7725),
    (-25.4, 0.2, None),
    (40.0, 9.2, 1.6583),
    (-15.78, 1.5, 1.80518),  # 15
    (-53.417, 0.0, None),  # 16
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
out["fat"] = focal_length(build(ROWS[4:6]))
out["fg1"] = focal_length(build(ROWS[0:4]))
out["fg3"] = focal_length(build(ROWS[6:11]))
out["fg4"] = focal_length(build(ROWS[11:16]))
out["ang"] = None  # this program cannot calculate it
print(json.dumps(out))
