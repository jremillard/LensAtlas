"""Wide-angle lens, 9 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (470.236, 15.97, 1.6223),  # 1
    (155.922, 104.44, None),
    (-649.982, 49.95, 1.80518),
    (-297.714, 49.15, None),
    (535.971, 36.86, 1.618),  # 5
    (113.778, 131.96, None),
    (217.689, 86.01, 1.70154),
    (-190.178, 14.01, 1.71736),
    (-565.632, 15.36, None),
    (841.143, 44.6, 1.6583),  # 10
    (-260.312, 16.46, None),
    (-172.018, 13.52, 1.80518),
    (218.193, 20.89, None),
    (801.641, 38.09, 1.6779),
    (-200.659, 1.23, None),  # 15
    (276.716, 37.6, 1.744),
    (-880.978, 179.002, None),  # 17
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
out["fg1"] = focal_length(build(ROWS[0:6]))
print(json.dumps(out))
