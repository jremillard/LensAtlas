"""Camera lens, 10 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (277.551, 27.225, 1.50378),  # 1
    (1639.988, 0.408, None),
    (134.694, 9.225, 1.56873),
    (63.474, 31.592, None),
    (187.755, 7.388, 1.51823),  # 5
    (65.483, 22.449, None),
    (0.0, 4.898, 1.51633),
    (0.0, 6.531, None),
    (246.939, 57.143, 1.80518),
    (-453.148, 16.327, None),  # 10
    (1755.101, 40.816, 1.7859),
    (-131.478, 0.408, None),
    (-246.939, 7.878, 1.80518),
    (176.858, 14.041, None),
    (-649.13, 6.122, 1.80518),  # 15
    (163.265, 34.694, 1.7725),
    (-147.092, 0.408, None),
    (298.396, 20.408, 1.83481),
    (-486.238, 150.855, None),  # 19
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
out["f_a"] = focal_length(build(ROWS[0:8]))
out["f_b"] = focal_length(build(ROWS[0:14]))
print(json.dumps(out))
