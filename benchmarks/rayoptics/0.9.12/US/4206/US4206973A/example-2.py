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
    (233.696, 13.45, 1.65844),  # 1
    (962.989, 0.61, None),
    (164.218, 5.31, 1.68893),
    (50.067, 15.95, None),
    (140.4, 10.61, 1.68893),  # 5
    (-897.416, 4.49, None),
    (-452.406, 3.27, 1.65844),
    (48.627, 9.87, None),
    (83.678, 53.37, 1.69895),
    (-313.835, 8.16, None),  # 10
    (417.888, 18.85, 1.7725),
    (-84.507, 7.73, None),
    (-80.807, 3.67, 1.80518),
    (175.545, 3.67, None),
    (-250.479, 9.7, 1.6935),  # 15
    (-67.241, 0.61, None),
    (-480.878, 8.27, 1.6935),
    (-128.052, 147.6, None),  # 18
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
