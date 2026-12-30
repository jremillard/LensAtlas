"""Projection lens, 8 elements, 100 mm, f/1.1. RayOptics 0.9.12.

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
    1: (-0.221333, -3.84252e-07, -2.09954e-11, -9.24327e-15, -9.51486e-19),
    3: (-0.0147879, 4.54389e-07, -9.43218e-11, 4.75584e-14, -6.68362e-18),
    11: (-0.0135108, 8.36081e-07, -9.6864e-11, 3.42831e-13, -2.38327e-16),
    12: (0.00419686, 7.9969e-07, -5.70252e-10, 1.03149e-12, -3.95263e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (213.21, 6.43, 1.49953),  # 1
    (892.86, 31.93, None),
    (-96.444, 5.71, 1.49953),
    (-99.207, 14.3, None),
    (394.3, 22.64, 1.59143),  # 5
    (-72.15, 2.5, 1.72311),
    (-642.64, 1.5, None),
    (69.686, 20.29, 1.59143),
    (-751.857, 24.04, None),
    (636.07, 5.0, 1.49953),  # 10
    (-587.77, 31.97, None),
    (-39.576, 3.0, 1.49217),
    (0.0, 3.79, None),
    (0.0, 12.19, 1.54),
    (0.0, 0.5344374, None),  # 15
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
