"""Video disc reading lens, five single glasses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 632.8  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.9144, 0.2232, 1.61656),  # 1
    (11.1307, 0.0833, None),
    (0.4211, 0.3079, 1.69426),
    (0.2095, 0.2681, None),
    (-0.2656, 0.2789, 1.69426),  # 5
    (-0.4027, 0.1154, None),
    (1.0976, 0.1969, 1.51463),
    (-0.9794, 0.025, None),
    (0.5232, 0.2825, 1.51463),
    (0.0, 0.175, None),  # 10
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
out["f_third"] = focal_length(build(ROWS[4:6]))
out["f_fourth"] = focal_length(build(ROWS[2:4]))
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
