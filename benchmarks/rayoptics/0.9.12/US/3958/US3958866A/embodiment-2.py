"""Symmetric copying lens with seven lenses, F/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (30.062, 7.17, 1.816),  # 1
    (61.62, 4.1, 1.6727),
    (21.731, 2.22, None),
    (32.979, 2.91, 1.7432),
    (48.451, 3.0, None),  # 5
    (659.947, 3.12, 1.5311),
    (-659.947, 3.0, None),
    (-48.451, 2.91, 1.7432),
    (-32.979, 2.22, None),
    (-21.731, 4.1, 1.6727),  # 10
    (-61.62, 7.17, 1.816),
    (-30.062, 80.14834, None),  # 12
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
out["f2"] = focal_length(build(ROWS[1:3]))
out["f4"] = focal_length(build(ROWS[5:7]))
print(json.dumps(out))
