"""Camera lens, 11 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (193.18, 24.59, 1.6779),  # 1
    (352.41, 0.55, None),
    (122.79, 8.2, 1.7859),
    (61.26, 35.08, None),
    (110.06, 8.2, 1.7859),  # 5
    (59.59, 10.93, None),
    (110.79, 5.46, 1.7859),
    (58.86, 10.93, None),
    (164.65, 19.6, 1.57501),
    (-932.08, 0.82, None),  # 10
    (172.18, 5.46, 1.6968),
    (47.67, 38.4, 1.5927),
    (-76.78, 8.74, None),
    (-140.51, 35.78, 1.8044),
    (-71.22, 5.46, 1.84666),  # 15
    (340.15, 4.37, None),
    (-266.73, 14.59, 1.618),
    (-76.4, 0.82, None),
    (-547.36, 15.57, 1.618),
    (-111.26, 202.1334, None),  # 20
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
