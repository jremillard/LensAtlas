"""Afocal telescope for a thermal imager, 7 times, germanium. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 46.63, None),  # 1
    (-254.02, 8.05, 4.003),
    (-117.35, 30.3, None),
    (54.61, 22.91, 4.003),
    (38.1, 12.92, None),  # 5
    (113.54, 3.5, 2.407),
    (0.0, 113.02, None),
    (-42.57, 5.09, 4.003),
    (-49.89, 0.005, None),
    (262.13, 7.39, 2.492),  # 10
    (201.68, 104.36, None),
    (-228.09, 12.0, 4.003),
    (-169.06, 0.0, None),  # 13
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
out["f_eyepiece"] = focal_length(build(ROWS[1:7]))
out["gamma"] = None  # this program cannot calculate it
print(json.dumps(out))
