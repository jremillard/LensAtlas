"""Zoom lens for a photographic enlarger, 10 elements, 95 to 123 mm, f/8 to f/9.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d19
    1: (339.91002, 0.57917, 137.79281),
    2: (378.28035, 5.20468, 94.79699),
    3: (400.27264, 14.38414, 63.62523),
}


def rows(d4, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-178.3555, 2.31, 1.845033),  # 1
        (38.7485, 2.17, None),
        (40.6244, 3.01, 1.677648),
        (-1411.471, d4, None),
        (55.5926, 2.66, 1.595274),  # 5
        (-243.2109, 0.14, None),
        (28.8336, 5.46, 1.605201),
        (-50.0528, 7.98, 1.776511),
        (31.8972, 9.8, None),
        (107.52, 2.59, 1.754548),  # 10
        (30.4352, 4.9, 1.52037),
        (-47.086, 1.05, None),
        (24.8572, 4.2, 1.518723),
        (27.5167, 19.25, None),
        (-20.7264, 2.1, 1.518723),  # 15
        (-113.6105, 2.24, None),
        (2758.6812, 6.3, 1.616859),
        (-29.8412, 2.1, 1.605201),
        (-244.6821, d19, None),  # 19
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
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
out["bf_1"] = focus(lens)
out["f_group_2"] = focal_length(build(table[4:19]))
out["f_front_part"] = focal_length(build(table[4:14]))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
