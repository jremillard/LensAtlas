"""Projection lens, 10 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1.2563, 0.0496, 1.5814),  # 1
    (0.4463, 0.1824, 1.497),
    (12.0837, 0.0017, None),
    (0.4186, 0.1333, 1.595),
    (2.3358, 0.2248, None),  # 5
    (-2.7687, 0.0221, 1.5371),
    (0.2274, 0.0647, None),
    (0.306, 0.0441, 1.7598),
    (5.2947, 0.022, None),
    (2.1129, 0.0193, 1.7144),  # 10
    (0.3018, 0.1212, None),
    (-0.2292, 0.0248, 1.718),
    (0.4935, 0.0896, 1.6204),
    (-0.4081, 0.0437, None),
    (3.5109, 0.0976, 1.6663),  # 15
    (-0.4402, 0.0017, None),
    (0.6401, 0.0702, 1.6798),
    (26.5577, 0.1299, None),
    (0.0, 0.3583, 1.5163),
    (0.0, 6.28805e-05, None),  # 20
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
out["F2"] = focal_length(build(ROWS[5:11]))
out["F3"] = focal_length(build(ROWS[11:18]))
out["F2S"] = focal_length(build(ROWS[9:11]))
print(json.dumps(out))
