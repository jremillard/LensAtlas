"""Relay lens for a head-mounted display, 8 elements, 12.218 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.61  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (58.04366, 1.0, 1.7552),  # 1
    (19.02574, 38.720647, None),
    (-12080.52179, 1.0, 1.48749),
    (11.1963, 1.522859, None),
    (21.28936, 1.0, 1.6727),  # 5
    (10.10267, 2.372624, 1.744),
    (-23.76406, 11.463429, None),
    (-256.7472, 1.0, 1.7552),
    (18.89849, 4.518314, 1.48749),
    (-14.81502, 16.623492, None),  # 10
    (22.49878, 9.00451, 1.55232),
    (-15.87987, 1.0, 1.7552),
    (0.0, 0.8528578, None),  # 13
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
out["F_2"] = focal_length(build(ROWS[0:2]))
out["F_1"] = None  # this program cannot calculate it
print(json.dumps(out))
