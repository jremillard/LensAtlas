"""Relay lens to use small-camera sensors with film lenses, 9 elements, 0.184 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.59  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 5.4, 1.90864),  # 1
    (-62.96342, 0.1, None),
    (39.29801, 6.23, 1.90864),
    (145.68096, 37.949, None),
    (160.09785, 0.9, 1.50349),  # 5
    (11.78913, 3.6, None),
    (-25.46913, 0.9, 1.50349),
    (19.55444, 3.3, 1.90864),
    (-89.97775, 0.6, None),
    (0.0, 76.62, 1.57125),  # 10
    (0.0, 0.9, None),
    (0.0, 22.1, None),
    (43.6562, 1.5, 1.67765),
    (40.75729, 3.5, None),
    (58.45638, 1.2, 1.81267),  # 15
    (29.62691, 4.2, 1.49926),
    (-47.20423, 2.7, None),
    (34.13319, 3.0, 1.75151),
    (663.15356, 4.9, None),
    (0.0, 11.0, 1.51872),  # 20
    (0.0, 29.0, 1.60718),
    (0.0, 8.912294, None),  # 22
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
out["f_2"] = focal_length(build(ROWS[4:9]))
out["f_3"] = focal_length(build(ROWS[12:19]))
out["f_r"] = focal_length(build(ROWS[4:19]))
print(json.dumps(out))
