"""Scanner lens, 7 elements, 56.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (41.871, 2.6, 1.48915),  # 1
    (109.44, 0.9, None),
    (21.694, 6.66, 1.57098),
    (-21.694, 1.2, 1.51678),
    (21.884, 4.8, None),  # 5
    (0.0, 4.8, None),
    (-12.481, 1.21, 1.57046),
    (29.779, 6.7, 1.57098),
    (-19.434, 1.15, None),
    (116.28, 4.6, 1.70557),  # 10
    (-24.637, 4.8, None),
    (-19.075, 2.2, 1.61669),
    (-85.878, 28.95654, None),  # 13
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
out["f_lens2"] = focal_length(build(ROWS[2:3] + [(ROWS[3][0], 0.0, None)]))
out["f_lens5"] = focal_length(build(ROWS[7:9]))
out["f_lens7"] = focal_length(build(ROWS[11:13]))
out["f_lens3"] = focal_length(build(ROWS[3:5]))
print(json.dumps(out))
