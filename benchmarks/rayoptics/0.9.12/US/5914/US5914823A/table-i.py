"""Camera lens, 7 elements, 25.76 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.0  # nm
STOP = 2
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (23.966, 9.9262, 1.47454),  # 1
    (11.28, 25.9857, None),
    (52.4481, 3.7473, 1.44491),
    (-22.0621, 0.1, None),
    (15.9527, 5.4006, 1.44491),  # 5
    (-16.6354, 0.7501, None),
    (-13.0937, 1.0, 1.47454),
    (9.5032, 1.0001, None),
    (11.3864, 6.7394, 1.44491),
    (-11.1132, 0.9999, None),  # 10
    (-13.9526, 1.0, 1.47454),
    (9.6928, 1.0, None),
    (11.2385, 4.8019, 1.44491),
    (0.0, 2.0, None),
    (0.0, 2.55, 1.47454),  # 15
    (0.0, 11.147991, None),  # 16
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
