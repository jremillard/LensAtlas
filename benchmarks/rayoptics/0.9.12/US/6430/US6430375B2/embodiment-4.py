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
    (13.206, 3.425, 1.72916),  # 5
    (-39.984, 2.584, None),
    (-10.653, 1.3, 1.80518),
    (33.742, 1.808, None),
    (-13.649, 3.535, 1.804),
    (-11.422, 0.2, None),  # 10
    (-88.349, 1.97, 1.7725),
    (-33.878, 0.2, None),
    (25.023, 5.769, 1.7725),
    (-25.023, 5.542, None),
    (-10.368, 1.5, 1.7859),  # 15
    (-86.666, 2.03, None),
    (-27.308, 7.0, 1.7859),
    (-13.878, 11.0, None),
    (51.491, 4.302, 1.834),
    (-51.491, 5.139, None),  # 20
    (21.685, 1.0, 1.84666),
    (11.243, 3.326, None),
    (43.274, 3.18, 1.72916),
    (-60.797, 6.91, None),
    (-26.361, 6.692, 1.7725),  # 25
    (-10.4, 1.0, 1.6398),
    (-18.935, 0.0, None),  # 27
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
