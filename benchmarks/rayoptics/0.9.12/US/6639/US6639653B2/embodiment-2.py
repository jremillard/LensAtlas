"""Measuring lens, telecentric on both sides, 0.2x, version 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 151.702  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (125.36, 13.0, 1.48749),  # 1
    (-67.71, 4.5, 1.62004),
    (-187.0, 120.0, None),
    (56.56, 10.0, 1.57099),
    (-82.5, 6.0, None),  # 5
    (-58.278, 3.8, 1.57501),
    (66.7, 36.278, None),
    (-40.0, 1.1, 1.6485),
    (14.003, 3.5, None),
    (31.65, 2.0, 1.58144),  # 10
    (15.994, 7.3, 1.72916),
    (-26.978, 14.2, None),
    (58.74, 2.0, 1.60342),
    (12.496, 8.2, 1.48749),
    (-25.654, 35.445, None),  # 15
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
out["f_front"] = focal_length(build(ROWS[0:7]))
out["f_rear"] = focal_length(build(ROWS[7:15]))
print(json.dumps(out))
