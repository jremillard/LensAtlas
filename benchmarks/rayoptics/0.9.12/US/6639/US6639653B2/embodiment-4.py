"""Measuring lens, telecentric on both sides, 0.2x, version 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it
DISTANCE = 161.051  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (96.68, 3.0, 1.8061),  # 1
    (51.315, 12.0, 1.62041),
    (-700.0, 120.0, None),
    (88.766, 6.0, 1.7433),
    (-33.937, 2.0, 1.59551),  # 5
    (-134.849, 5.0, None),
    (-54.0, 3.0, 1.60738),
    (81.51, 32.583, None),
    (-12.159, 1.2, 1.54072),
    (10.16, 5.0, 1.741),  # 10
    (-14.72, 5.0, None),
    (-7.8, 3.0, 1.51823),
    (-14.259, 11.0, None),
    (44.09, 2.0, 1.7495),
    (12.398, 6.5, 1.64),  # 15
    (-27.837, 26.213, None),  # 16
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
