"""Telescope, 5 elements, angular magnification 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (53.287, 4.2, 1.51633),  # 1
    (-40.6379, 1.5, 1.62045),
    (-157.1044, 15.8426, None),
    (0.0, 45.915, 1.5231),
    (0.0, 1.9, None),  # 5
    (0.0, 45.915, 1.5231),
    (0.0, 15.5, None),
    (279.7727, 1.2, 1.7847),
    (11.1726, 6.0, 1.58313),
    (-13.7884, 0.25, None),  # 10
    (13.6542, 4.0, 1.58913),
    (-37.7519, 11.0, None),
    (0.0, -1000.138, None),  # 13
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


def angular_magnification(opm):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    ray = opm["analysis_results"]["parax_data"].pr_ray
    return abs(float(ray[-2][1]) / float(ray[0][1]))


out = {}
out["fob"] = focal_length(build(ROWS[0:3]))
out["foc"] = focal_length(build(ROWS[7:12]))
lens = build(ROWS)
out["gamma"] = angular_magnification(lens)
print(json.dumps(out))
