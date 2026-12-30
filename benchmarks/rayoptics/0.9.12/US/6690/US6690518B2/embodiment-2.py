"""Telescope objective with camera attachment, 1000 mm, f/12.5, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (178.4, 16.7, 1.497),  # 1
    (-198.4, 2.4, None),
    (-198.4, 6.0, 1.67003),
    (-1583.3, 218.8, None),
    (-171.7, 2.6, 1.5168),  # 5
    (-243.9, 78.0, None),
    (0.0, 47.6, 1.5168),
    (0.0, 7.0, None),
    (0.0, 53.6, 1.5168),
    (0.0, 70.75, None),  # 10
    (26.766, 5.56, 1.6968),
    (-86.0, 14.29, None),
    (10.194, 3.0, 1.51633),
    (10.968, 10.18, None),
    (-6.515, 2.75, 1.801),  # 15
    (14.98, 5.25, 1.6968),
    (-11.525, 3.13, None),
    (-157.605, 3.45, 1.7725),
    (-19.38, 101.85, None),  # 19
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


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
out["fo"] = focal_length(build(ROWS[0:10]))
out["fa"] = focal_length(build(ROWS[10:19]))
out["m"] = None  # this program cannot calculate it
print(json.dumps(out))
