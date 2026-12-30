"""Measuring lens, telecentric on both sides, 0.2x, version 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it
DISTANCE = 159.623  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (95.262, 3.0, 1.8061),  # 1
    (51.5, 12.0, 1.62041),
    (-840.0, 120.0, None),
    (87.985, 6.0, 1.7433),
    (-34.9, 2.0, 1.59551),  # 5
    (-137.0, 5.0, None),
    (-52.483, 3.0, 1.60738),
    (88.0, 33.257, None),
    (-27.856, 1.2, 1.51742),
    (14.66, 4.1, None),  # 10
    (35.285, 1.5, 1.59551),
    (15.64, 6.3, 1.7433),
    (-32.822, 13.0, None),
    (41.019, 2.5, 1.6727),
    (12.67, 8.6, 1.5168),  # 15
    (-30.5, 33.175, None),  # 16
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
out["f_front"] = focal_length(build(ROWS[0:8]))
out["f_rear"] = focal_length(build(ROWS[8:16]))
print(json.dumps(out))
