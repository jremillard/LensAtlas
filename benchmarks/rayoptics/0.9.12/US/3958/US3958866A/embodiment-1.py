"""Symmetric copying lens with seven lenses, F/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (30.077, 5.16, 1.7859),  # 1
    (146.415, 3.55, None),
    (165.149, 2.3, 1.6727),
    (21.543, 2.42, None),
    (32.091, 2.86, 1.72),  # 5
    (47.368, 2.91, None),
    (407.04, 3.06, 1.5317),
    (-407.04, 2.91, None),
    (-47.368, 2.86, 1.72),
    (-32.091, 2.42, None),  # 10
    (-21.543, 2.3, 1.6727),
    (-165.149, 3.55, None),
    (-146.415, 5.16, 1.7859),
    (-30.077, 77.68568, None),  # 14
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
out["f2"] = focal_length(build(ROWS[2:4]))
out["f4"] = focal_length(build(ROWS[6:8]))
print(json.dumps(out))
