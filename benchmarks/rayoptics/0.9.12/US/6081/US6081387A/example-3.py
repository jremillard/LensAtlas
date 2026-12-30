"""Projection lens for a television tube, corrected for heat. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 1.44095e-05, -2.58231e-06, 5.84728e-08, -1.92544e-09, -4.48762e-12, 3.86425e-13, 0.0, 3.2772e-18),
    2: (0.0, -9.65318e-06, 1.94048e-06, -9.76061e-08, 1.68234e-09, 1.87336e-12, -8.52746e-14, 0.0, 1.38583e-17),
    5: (0.0, 7.29028e-07, -6.54176e-07, 8.54509e-09, -1.05866e-09, 7.62347e-11, -7.66596e-13, 0.0, -6.81724e-17),
    6: (0.0, -7.35794e-06, -6.75104e-07, -1.23404e-07, 3.00334e-09, 1.77574e-11, -5.97151e-13, 0.0, -4.88865e-17),
    7: (0.0, 5.58232e-06, -3.55523e-06, 1.97478e-07, -8.47007e-09, 6.4676e-11, 3.31989e-12, 0.0, -1.26959e-15),
    8: (0.0, -4.27221e-05, 3.76013e-06, -1.19546e-07, -3.1589e-10, 8.25041e-12, 2.22764e-12, 0.0, -7.36831e-16),
    9: (0.0, -0.000290344, 2.12294e-05, -7.95632e-07, 7.60148e-09, 5.66648e-12, 3.13935e-12, 0.0, -1.78424e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (81.884, 6.5, 1.49383),  # 1
    (129.379, 14.0, None),
    (168.387, 20.0, 1.59142),
    (-90.342, 1.2, None),
    (231.936, 9.0, 1.49383),  # 5
    (318.53, 14.54, None),
    (1357.89, 8.5, 1.49383),
    (-121.945, 27.67, None),
    (-48.815, 4.0, 1.49383),
    (-45.0, 9.24, 1.445),  # 10
    (0.0, 14.1, 1.5656),  # 11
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
out["f_G1"] = focal_length(build(ROWS[0:2], first=1))
out["f_G2"] = focal_length(build(ROWS[2:4], first=3))
out["f_G34"] = focal_length(build(ROWS[4:8], first=5))
out["f0"] = None  # this program cannot calculate it
print(json.dumps(out))
