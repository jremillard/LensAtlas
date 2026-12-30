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
    1: (10.701, 0.2347, 2.0114, -0.005156822),
    2: (13.5559, 0.2499, 1.9796, 0.006317185),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.2041, -0.09255, 0.03633, -0.005818),
    2: (0.0, 0.2495, 0.03374, -0.03123, 0.0809),
    5: (0.0, -0.01799, -0.007938, -0.005907, 0.07692),
    6: (0.0, -0.07556, -0.04197, 0.0727, -0.0004669),
    8: (0.0, -0.06891, -0.09761, -0.1095, -0.07635),
    9: (0.0, 0.2417, 0.15567, -0.06534, -0.08228),
    17: (-7.8492, -0.04112, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (2.8283, 0.2225, 1.4902),  # 1
        (0.9936, 0.6604, None),
        (1.758, 0.1205, 1.6315),
        (0.7648, 0.8367, None),
        (3.6034, 0.1761, 1.5836),  # 5
        (-3.1815, d6, None),
        (0.0, 0.4942, None),
        (-1.4393, 0.0806, 1.491),
        (-1.4916, 0.0343, None),
        (19.3166, 0.3522, 1.5068),  # 10
        (-1.0307, 0.0037, None),
        (-3.5565, 0.0927, 1.8467),
        (2.484, 0.0065, None),
        (2.4532, 0.4037, 1.5824),
        (-1.5715, d15, None),  # 15
        (0.0, 0.0371, 1.4902),
        (-1.8232, 0.1854, None),
        (0.0, 0.0556, 1.5163),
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
