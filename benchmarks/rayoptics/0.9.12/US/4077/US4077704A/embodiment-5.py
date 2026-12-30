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
    (0.8161, 0.1625, 1.60018),  # 1
    (7.5383, 0.0132, None),
    (0.5258, 0.3164, 1.72309),
    (0.2666, 0.3424, None),
    (-0.2763, 0.2347, 1.60018),  # 5
    (-0.4057, 0.0563, None),
    (-11.4344, 0.227, 1.60018),
    (-0.7658, 0.0602, None),
    (0.6254, 0.367, 1.72309),
    (2.8161, 0.212, None),  # 10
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
