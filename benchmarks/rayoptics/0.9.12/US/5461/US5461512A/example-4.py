"""Zoom lens, 8 elements, 30.62 to 86.53 mm, f/4.1 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (12.5, 14.805, 11.67),
    2: (9.901, 6.375, 39.93),
    3: (7.12, 1.328, 86.7),
}


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (51.5789, 1.5, 1.71616),  # 1
        (15.3923, 8.338, None),
        (41.6405, 4.0, 1.76167),
        (-321.578, d4, None),
        (0.0, 1.0, None),  # 5
        (107.407, 6.454, 1.58566),
        (-15.3498, 0.364, None),
        (-14.2795, 1.2, 1.75458),
        (24.8353, 6.037, 1.51872),
        (-16.4388, 0.833, None),  # 10
        (45.1331, 5.019, 1.48914),
        (-45.133, d12, None),
        (-33.2522, 4.796, 1.76167),
        (-20.416, 3.102, None),
        (-18.1258, 1.5, 1.71616),  # 15
        (74.5288, d16, None),  # 16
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
out["fg_1"] = focal_length(build(table[0:4]))
out["fg_2"] = focal_length(build(table[5:12]))
out["fg_3"] = focal_length(build(table[12:16]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
