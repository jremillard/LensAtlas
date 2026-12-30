"""Telephoto lens with focusing converter 1.6x, 480 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d21, d32
    1: (1e10, 30.45, 47.542),
    2: (19615.466, 38.344, 39.648),
}


def rows(d21, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (443.373, 14.5, 1.49782),  # 1
        (-745.663, 0.5, None),
        (235.41, 21.0, 1.49782),
        (-599.816, 6.85, None),
        (-527.848, 6.0, 1.7495),  # 5
        (473.787, 1.7, None),
        (176.9, 15.0, 1.49782),
        (558.189, 102.701, None),
        (749.672, 8.0, 1.79504),
        (-189.496, 3.65, 1.51454),  # 10
        (125.271, 12.0, None),
        (-148.765, 4.8, 1.4645),
        (97.985, 28.388, None),
        (-1754.216, 1.5, 1.68893),
        (110.0, 7.75, 1.6935),  # 15
        (-317.94, 2.0, None),
        (169.454, 2.4, 1.69895),
        (113.525, 8.0, 1.6968),
        (-254.06, 31.504, None),
        (0.0, 2.0, 1.5168),  # 20
        (0.0, d21, None),
        (61.26, 1.3, 1.84042),
        (35.462, 5.0, 1.54814),
        (-66.991, 3.0, None),
        (-48.242, 1.5, 1.84042),  # 25
        (50.0, 4.5, 1.59507),
        (-53.92, 2.0, None),
        (-75.319, 1.5, 1.84042),
        (50.0, 5.5, 1.61293),
        (-34.509, 0.2, None),  # 30
        (-46.749, 1.8, 1.84042),
        (1310.653, d32, None),  # 32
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["f_converter"] = focal_length(build(table[21:32]))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_near"] = magnification(lens)
print(json.dumps(out))
