"""Zoom lens, 19 elements, 7.8 to 52.35 mm, f/2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.39  # no value depends on it

POSITIONS = {  # d8, d16, d22, d27, d34
    1: (0.79674, 9.73443, 0.58097, 7.78114, 25.20443),
    2: (19.59573, 0.82963, 18.54715, 1.18423, 33.99531),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 1.859e-05, 4.6947e-07, -7.2232e-09, 2.7844e-11),
    29: (0.0, 3.3924e-05, 7.1976e-10, -3.199e-10, 2.0128e-12),
}  # fmt: skip


def rows(d8, d16, d22, d27, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.77, None),  # 1
        (0.0, 2.5, 1.5168),
        (0.0, 0.8, None),
        (68.2442, 1.5, 1.860741),
        (33.7783, 11.8, 1.593189),  # 5
        (-343.7562, 0.05, None),
        (27.005, 7.0, 1.748099),
        (67.2635, d8, None),
        (112.5317, 1.2, 1.840421),
        (9.5639, 4.3, None),  # 10
        (-20.7077, 0.8, 1.840421),
        (9.976, 3.5, 1.69911),
        (-10.6698, 0.3, None),
        (-9.7544, 0.8, 1.840421),
        (17.0776, 2.5, 1.74),  # 15
        (-283.817, d16, None),
        (0.0, 1.5, None),
        (65.0682, 4.5, 1.48749),
        (-7.1783, 1.0, 1.772789),
        (-15.2368, 0.054, None),  # 20
        (-103.0597, 2.7, 1.48749),
        (-12.2145, d22, None),
        (-19.0418, 1.0, 1.748099),
        (73.3497, 0.2, None),
        (28.2941, 5.0, 1.6727),  # 25
        (-12.8238, 0.8, 1.713),
        (-337.8415, d27, None),
        (26.5356, 3.5, 1.51835),
        (-46.5262, 0.1, None),
        (396.0539, 1.0, 1.860741),  # 30
        (18.1581, 3.7, 1.49782),
        (-56.1679, 0.1, None),
        (41.0877, 3.7, 1.49782),
        (-45.1588, d34, None),  # 34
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
out["fg1"] = focal_length(build(table[3:8], first=4))
out["fg2"] = focal_length(build(table[8:16], first=9))
out["fg3"] = focal_length(build(table[16:22], first=17))
out["fg4"] = focal_length(build(table[22:27], first=23))
out["fg5"] = focal_length(build(table[27:34], first=28))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
