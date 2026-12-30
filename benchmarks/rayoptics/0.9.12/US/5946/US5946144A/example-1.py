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

POSITIONS = {  # object distance, d6, d18, d22
    1: (10.2233, 0.6815, 2.2427, 0.005039973),
    2: (13.0731, 0.7155, 2.2196, 0.006942287),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.08017, -0.02765, 0.005868, -0.0003679),
    2: (0.0, 0.07947, 0.007336, -0.03549, 0.01378),
    5: (0.0, -0.03382, 0.005365, -0.02235, 0.04393),
    6: (0.0, -0.01089, 0.004016, 0.008496, -0.00778),
    8: (0.0, 0.03967, -0.2292, -0.05579, -0.01381),
    9: (0.0, 0.4012, 0.1848, -0.0303, -0.03589),
    20: (-7.3426, -0.037, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (5.9423, 0.248, 1.4902),  # 1
        (1.3713, 1.1393, None),
        (8.7572, 0.1344, 1.5163),
        (1.6803, 1.0386, None),
        (2.597, 0.1964, 1.5836),  # 5
        (21.2455, d6, None),
        (0.0, 0.1563, None),
        (-1.2598, 0.0899, 1.491),
        (-1.5424, 0.0588, None),
        (-1.7888, 0.0724, 1.6338),  # 10
        (-20.8276, 0.0041, None),
        (-76.4228, 0.3035, 1.6411),
        (-1.0117, 0.0041, None),
        (-382.3946, 0.3824, 1.5368),
        (-1.1065, 0.0041, None),  # 15
        (-1.3386, 0.1038, 1.8467),
        (4.5533, 0.4066, 1.6285),
        (-1.5795, d18, None),
        (0.0, 0.0413, 1.4902),
        (-1.7086, 0.2067, None),  # 20
        (0.0, 0.062, 1.5163),
        (0.0, d22, None),  # 22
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
