"""Zoom viewfinder, angular magnification 0.305 to 0.535. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (5.973, 2.076, 4.34),
    2: (2.427, 7.353, 2.551),
    3: (0.8, 10.606, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.5674809254, -0.0009062392257513, 3.696955047015e-05, -2.717427325575e-06, 6.40075723323e-08),
    6: (-6.5443932084, -0.0009594690874559, 2.3377605906e-05, 2.862749166846e-07, 1.495605052993e-08),
    16: (-9.2058469713, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (75.109, 0.8, 1.49176),  # 1
        (13.995, d2, None),
        (9.214, 2.4, 1.49176),
        (-12.697, d4, None),
        (0.0, 1.86, 1.49176),  # 5
        (-6.629, d6, None),
        (-7.0, 1.0, 1.49176),
        (-7.93, 0.8, None),
        (0.0, 0.75, 1.5168),
        (0.0, 0.55, 1.5168),  # 10
        (0.0, 0.95, None),
        (0.0, 27.2, 1.49176),
        (0.0, 0.2, 1.5168),
        (0.0, 3.3, None),
        (0.0, 0.0, None),  # 15
        (26.562, 4.0, 1.49176),
        (-21.06, 0.0, None),  # 17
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


out = {}
table = rows(*POSITIONS[1])
out["f_1"] = focal_length(build(table[0:2], first=1))
print(json.dumps(out))
