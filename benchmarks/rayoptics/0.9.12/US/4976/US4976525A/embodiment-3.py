"""Projection lens, 9 elements, 100 mm, f/1.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.220025, -2.81464e-07, -3.47221e-11, -7.12764e-15, -4.12087e-18),
    2: (0.0003099, 1.69319e-07, 2.53737e-11, -3.89638e-15, -3.39891e-19),
    3: (0.004382, 2.29074e-07, -9.78733e-11, 5.47736e-14, -3.69366e-18),
    4: (0.0571574, -2.35374e-07, -2.7592e-11, 8.79905e-15, 1.28649e-18),
    11: (-0.013476, 7.8643e-07, -9.78588e-11, 3.43015e-13, -2.38324e-16),
    12: (0.0135409, 7.19052e-07, -5.94722e-10, 1.02119e-12, -4.05186e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (166.1, 6.43, 1.49217),  # 1
    (365.38, 26.85, None),
    (-143.09, 5.71, 1.49217),
    (-121.46, 11.02, None),
    (553.29, 22.64, 1.59143),  # 5
    (-72.75, 2.5, 1.72311),
    (-644.49, 6.27, None),
    (69.741, 20.29, 1.59143),
    (-748.9, 24.09, None),
    (640.68, 5.0, 1.49217),  # 10
    (-492.16, 30.5, None),
    (-40.355, 3.0, 1.49217),
    (0.0, 13.51, 1.443),
    (0.0, 5.86, 1.54),
    (-1780.0, 0.4519281, None),  # 15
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f1"] = focal_length(build(ROWS[0:2], first=1))
print(json.dumps(out))
