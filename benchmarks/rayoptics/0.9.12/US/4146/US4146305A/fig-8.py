"""Zoom lens, 18 elements, 11.129 to 109.24 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.56  # no value depends on it

POSITIONS = {  # d6, d11, d14, d33
    1: (0.8281, 63.25, 1.5, 11.73),
    2: (46.6361, 11.4169, 7.5281, 11.73),
    3: (60.5777, 3.4896, 1.5138, 11.73),
}


def rows(d6, d11, d14, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (172.36, 4.0, 1.80518),  # 1
        (77.73, 1.2, None),
        (78.88, 17.0, 1.60311),
        (-350.23, 0.2, None),
        (74.78, 10.25, 1.60311),  # 5
        (280.66, d6, None),
        (138.98, 1.5, 1.713),
        (25.29, 8.42, None),
        (-35.7, 1.5, 1.713),
        (27.17, 5.0, 1.80518),  # 10
        (235.35, d11, None),
        (-38.58, 1.25, 1.7725),
        (50.59, 4.0, 1.80518),
        (-1267.41, d14, None),
        (0.0, 2.5, None),  # 15
        (-116.08, 8.09, 1.53256),
        (-20.88, 0.91, None),
        (-20.12, 1.5, 1.8061),
        (-41.33, 16.9, None),
        (95.48, 8.32, 1.60311),  # 20
        (-143.6, 19.6, None),
        (-479.37, 6.34, 1.48749),
        (-79.47, 0.3, None),
        (235.35, 2.1, 1.834),
        (57.37, 10.79, 1.64),  # 25
        (-132.6, 0.3, None),
        (140.85, 11.64, 1.48749),
        (-43.22, 2.0, 1.7495),
        (-350.23, 0.3, None),
        (56.82, 6.94, 1.48749),  # 30
        (2040.02, 3.0, None),
        (0.0, 65.0, 1.51633),
        (0.0, d33, None),  # 33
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
out["f_a"] = focal_length(build(table[0:6]))
out["f_b"] = focal_length(build(table[6:11]))
out["f_c"] = focal_length(build(table[11:14]))
out["f_d"] = focal_length(build(table[15:19]))
out["f_e"] = focal_length(build(table[19:21]))
out["f_f"] = focal_length(build(table[21:31]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
