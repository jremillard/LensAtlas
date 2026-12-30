"""Projection lens for a television tube, 89.894 mm, six lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.882964, -5.842e-08, -4.0007e-10, 6.434e-14, -4.381e-19),
    2: (3.331045, -6.086e-08, -4.104e-10, 1.274e-13, -1.052e-17),
    4: (-99.142385, 1.126e-07, 1.21e-10, 1.978e-14, -2.791e-18),
    5: (-2.29465, 4.261e-08, -3.628e-11, -5.793e-15, -2.079e-18),
    9: (-162.951939, -1.796e-08, 5.04e-11, -9.532e-14, 7.232e-17),
    10: (8.798351, 1.002e-06, 6.651e-11, 8.984e-14, 3.255e-18),
    11: (0.391387, -3.605e-07, -2e-10, 5.406e-13, -1.133e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (79.40808, 8.0, 1.4915),  # 1
    (106.54364, 30.764695, None),
    (0.0, 0.0, None),
    (-325.94296, 7.251958, 1.4915),
    (-220.18334, 0.41565, None),  # 5
    (70.38548, 23.002122, 1.58913),
    (-112.57873, 4.0, 1.7552),
    (-264.6104, 14.595114, None),
    (665.72211, 8.0, 1.4915),
    (-290.20531, 32.470461, None),  # 10
    (-50.0, 3.5, 1.5),
    (-52.0, 9.0, 1.4392),
    (0.0, 14.1, 1.5399),
    (-350.0, -0.35, None),  # 14
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
