"""Zoom lens, 7 elements, 30.63 to 86.59 mm, f/4.1 to 8.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d11, d15
    1: (60.013, 10.17, 10.16),
    2: (26.042, 2.333, 30.24),
    3: (1.439, 1.11, 50.2),
}


def rows(d2, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-460.06, 3.0, 1.51872),  # 1
        (45.093, d2, None),
        (50.887, 14.42, 1.71616),
        (-206.036, 4.477, None),
        (19.6276, 8.159, 1.51872),  # 5
        (55.977, 4.294, None),
        (-48.5177, 2.4, 1.76167),
        (20.3558, 1.923, None),
        (29.1091, 3.596, 1.62286),
        (-29.1091, 2.551, None),  # 10
        (0.0, d11, None),
        (-48.007, 3.982, 1.76167),
        (-19.1574, 1.605, None),
        (-15.7039, 3.0, 1.71616),
        (-67.5502, d15, None),  # 15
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg_1"] = focal_length(build(table[0:2]))
out["fg_2"] = focal_length(build(table[2:10]))
out["fg_3"] = focal_length(build(table[11:15]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
