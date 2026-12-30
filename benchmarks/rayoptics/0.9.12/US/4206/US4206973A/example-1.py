"""Wide-angle lens, 9 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (187.845, 14.98, 1.6031),  # 1
    (771.918, 0.61, None),
    (166.237, 5.31, 1.62004),
    (44.714, 18.82, None),
    (174.208, 7.55, 1.63636),  # 5
    (583.384, 6.12, None),
    (559.282, 3.27, 1.62299),
    (50.794, 10.0, None),
    (89.876, 44.33, 1.7552),
    (-392.261, 8.16, None),  # 10
    (403.404, 21.63, 1.6935),
    (-76.404, 5.06, None),
    (-83.343, 4.73, 1.80518),
    (159.769, 3.8, None),
    (-320.816, 10.78, 1.6968),  # 15
    (-69.38, 0.61, None),
    (-447.604, 8.65, 1.6968),
    (-126.982, 151.5, None),  # 18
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["f_b"] = focal_length(build(ROWS[0:8]))
out["f_a"] = focal_length(build(ROWS[0:6]))
print(json.dumps(out))
