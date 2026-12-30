"""Wide-angle projection lens with a Fresnel lens, 12 and 15 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d6, d15, d19
    1: (10.7921, 0.207, 1.8359, 0.006029929),
    2: (13.6976, 0.2239, 1.8171, 0.005812849),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.2402, -0.1125, 0.05244, -0.008243),
    2: (0.0, 0.2956, 0.005078, 0.01067, 0.1088),
    5: (0.0, -0.04879, -0.07411, -0.01287, 0.0848),
    6: (0.0, -0.1178, -0.09447, -0.1152, -0.00621),
    8: (0.0, -0.1665, -0.05786, -0.1031, -0.07671),
    9: (0.0, 0.1515, 0.1975, -0.03521, -0.05718),
    17: (-7.9807, -0.03372, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (2.103, 0.1952, 1.4902),  # 1
        (0.8768, 0.5236, None),
        (1.3702, 0.1115, 1.6669),
        (0.7297, 0.7738, None),
        (6.5647, 0.1766, 1.5836),  # 5
        (-2.3802, d6, None),
        (0.0, 0.5931, None),
        (-1.5977, 0.0809, 1.491),
        (-1.4856, 0.0038, None),
        (-66.9223, 0.3625, 1.6236),  # 10
        (-1.0789, 0.0037, None),
        (-2.4235, 0.0929, 1.8467),
        (3.092, 0.0037, None),
        (2.9613, 0.4333, 1.6284),
        (-1.5784, d15, None),  # 15
        (0.0, 0.0372, 1.4902),
        (-2.0425, 0.1859, None),
        (0.0, 0.0558, 1.5163),
        (0.0, d19, None),  # 19
    ]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_1"] = magnification(lens)
out["fg1"] = focal_length(build(table[0:6], first=1))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
