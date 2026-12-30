"""Symmetrical copying lens, 6 elements, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.1591, 0.027, 1.63854),  # 1
    (0.3057, 0.018, 1.58144),
    (0.1309, 0.0328, None),
    (0.2247, 0.0282, 1.53996),
    (0.3209, 0.02125, None),  # 5
    (0.0, 0.02125, None),
    (-0.3209, 0.0282, 1.53996),
    (-0.2247, 0.0328, None),
    (-0.1309, 0.018, 1.58144),
    (-0.3057, 0.027, 1.63854),  # 10
    (-0.1591, 1.876475, None),  # 11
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
out["f_g1"] = focal_length(build(ROWS[0:3]))
out["f_e3"] = focal_length(build(ROWS[3:5]))
print(json.dumps(out))
