"""Optical disc lens, NA 0.65, 6 lenses with a long working distance. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 820.0  # nm
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.1881, 0.4835, 1.68702),  # 1
    (-2.0298, 0.1203, 1.76349),
    (0.0, 0.1491, None),
    (-1.6478, 0.1203, 1.76349),
    (2.1054, 0.3368, 1.49226),  # 5
    (0.0, 0.1924, None),
    (3.841, 0.4787, 1.49226),
    (-2.4535, 0.0241, None),
    (3.2305, 0.4089, 1.76061),
    (-5.3187, 0.0241, None),  # 10
    (0.842, 0.433, 1.76061),
    (1.6841, 0.34248, None),
    (0.0, 0.3608, 1.49388),  # 13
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["focal_first"] = focal_length(build(ROWS[0:3]))
out["focal_front"] = focal_length(build(ROWS[0:6]))
out["focal_last"] = focal_length(build(ROWS[6:12]))
out["focus_without_disc"] = None  # this program cannot calculate it
print(json.dumps(out))
