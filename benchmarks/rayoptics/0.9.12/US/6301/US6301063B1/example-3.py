"""Scanner lens, 7 elements, 56.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (26.404, 2.7, 1.48915),  # 1
    (110.46, 0.15, None),
    (18.84, 5.65, 1.59447),
    (-22.306, 1.01, 1.57392),
    (14.274, 2.4, None),  # 5
    (0.0, 6.09, None),
    (-12.236, 1.01, 1.57046),
    (39.496, 5.0, 1.6052),
    (-18.927, 0.33, None),
    (-547.1, 3.5, 1.70557),  # 10
    (-21.842, 3.93, None),
    (-18.975, 2.4, 1.61669),
    (-44.946, 32.67454, None),  # 13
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
