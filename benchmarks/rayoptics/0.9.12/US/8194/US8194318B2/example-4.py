"""Telescope objective, 7 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2120.571, 3.5, 1.74443),  # 1
    (131.6, 9.0, 1.49782),
    (-281.039, 0.5, None),
    (122.96, 7.5, 1.49782),
    (2723.58, 134.954, None),  # 5
    (-135.38, 4.0, 1.72825),
    (-43.874, 2.0, 1.62374),
    (90.1, 27.594, None),
    (99.35, 4.5, 1.51823),
    (-82.48, 2.0, 1.64769),  # 10
    (-310.75, 24.114, None),
    (0.0, 57.37, 1.5168),
    (0.0, 2.0, None),
    (0.0, 107.72, 1.5168),
    (0.0, 3.0, None),  # 15
    (0.0, 3.0, 1.5168),
    (0.0, 31.4, None),  # 17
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
out["f_g1"] = focal_length(build(ROWS[0:5]))
out["f_g2"] = focal_length(build(ROWS[5:8]))
print(json.dumps(out))
