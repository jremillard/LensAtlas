"""Viewfinder with relay lens for a reflex camera, magnification 0.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (105.0, 7.4, 1.56883),  # 1
    (0.0, 0.0, None),
    (0.0, 115.862, 1.56883),
    (0.0, 1.5, None),
    (13.168, 3.476, 1.72916),  # 5
    (-37.368, 2.548, None),
    (-10.778, 1.3, 1.80518),
    (31.257, 1.983, None),
    (-13.701, 3.414, 1.804),
    (-11.458, 0.2, None),  # 10
    (-84.987, 2.186, 1.7725),
    (-35.771, 0.2, None),
    (25.288, 5.761, 1.7725),
    (-25.288, 5.95, None),
    (-10.089, 1.5, 1.7859),  # 15
    (-73.98, 1.958, None),
    (-28.963, 6.415, 1.7725),
    (-13.489, 11.0, None),
    (51.915, 4.31, 1.834),
    (-51.915, 5.747, None),  # 20
    (25.159, 1.0, 1.84666),
    (11.444, 2.933, None),
    (34.9, 3.461, 1.72916),
    (-65.507, 6.936, None),
    (-26.968, 6.221, 1.7725),  # 25
    (-10.4, 1.0, 1.62004),
    (-19.332, 0.0, None),  # 27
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
out["f_relay"] = focal_length(build(ROWS[4:18]))
out["f_magnifier"] = focal_length(build(ROWS[18:27]))
out["f_relay_negative"] = focal_length(build(ROWS[14:16]))
out["f_magnifier_negative"] = focal_length(build(ROWS[20:22]))
print(json.dumps(out))
