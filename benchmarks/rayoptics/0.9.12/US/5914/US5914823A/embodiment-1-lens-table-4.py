"""Camera lens, 7 elements, 25.75 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.0  # nm
STOP = 2
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (22.4734, 10.0088, 1.47454),  # 1
    (11.0857, 23.4071, None),
    (132.1196, 3.4406, 1.44491),
    (-20.0776, 0.1, None),
    (14.6176, 6.1359, 1.44491),  # 5
    (-11.7794, 0.0, None),
    (-11.7794, 0.9498, 1.47454),
    (8.4994, 0.0, None),
    (8.4994, 6.9201, 1.44491),
    (-14.7415, 1.355, None),  # 10
    (-12.2623, 4.8411, 1.47454),
    (9.4213, 1.2466, None),
    (11.3787, 4.2154, 1.44491),
    (15532.512, 2.0, None),
    (0.0, 2.55, 1.47454),  # 15
    (0.0, 5.795028, None),  # 16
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
out["f_g1"] = focal_length(build(ROWS[0:4]))
out["f_g2"] = focal_length(build(ROWS[4:10]))
out["f_g3"] = focal_length(build(ROWS[10:14]))
out["f_e3"] = focal_length(build(ROWS[4:6]))
out["f_e4"] = focal_length(build(ROWS[6:8]))
out["f_e5"] = focal_length(build(ROWS[8:10]))
print(json.dumps(out))
