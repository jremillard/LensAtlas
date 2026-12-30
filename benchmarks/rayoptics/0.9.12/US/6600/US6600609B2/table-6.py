"""Telephoto lens, 9 elements, 1 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.47936, 0.06913, 1.79982),  # 1
    (1.026, 0.00133, None),
    (0.31759, 0.09334, 1.73243),
    (0.53385, 0.02333, 1.80757),
    (0.21528, 0.04257, None),  # 5
    (0.33471, 0.06667, 1.56155),
    (1.63423, 0.03939, None),
    (6.40146, 0.014, 1.59143),
    (0.14435, 0.0458, 1.62409),
    (0.25343, 0.20772, None),  # 10
    (2.13582, 0.06667, 1.56433),
    (-0.30838, 0.03527, None),
    (-0.19677, 0.03334, 1.76894),
    (-29.6051, 0.08, 1.80403),
    (-0.25649, 0.4000105, None),  # 15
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
out["f1"] = focal_length(build(ROWS[0:7]))
out["f2"] = focal_length(build(ROWS[7:10]))
out["f3"] = focal_length(build(ROWS[10:15]))
print(json.dumps(out))
