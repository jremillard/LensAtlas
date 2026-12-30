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
    1: (-0.221211, -4.60253e-07, 1.80221e-11, -1.37957e-15, -2.24295e-19),
    3: (-0.00327266, 5.13439e-07, -8.80387e-11, 1.92314e-14, -2.83344e-18),
    11: (-0.0126443, 1.072e-06, -4.88974e-11, 3.45675e-13, -1.90975e-16),
    12: (-0.039329, 7.64942e-07, -3.31122e-10, 7.64502e-13, -2.46459e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-14285.7, 3.57, 1.49217),  # 1
    (-571.43, 39.32, None),
    (217.59, 7.14, 1.49217),
    (375.94, 9.77, None),
    (208.85, 22.64, 1.59143),  # 5
    (-85.036, 2.5, 1.72311),
    (1785.7, 5.21, None),
    (67.116, 20.29, 1.59143),
    (-1098.9, 17.78, None),
    (240.81, 2.64, 1.49217),  # 10
    (502.77, 37.7, None),
    (-36.573, 3.0, 1.49217),
    (0.0, 4.64, None),
    (0.0, 12.14, 1.54),
    (0.0, -0.1493833, None),  # 15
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
