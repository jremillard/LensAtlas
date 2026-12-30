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
    1: (0.0, 1.68942e-05, -2.5033e-06, 5.91103e-08, -1.90038e-09, -3.05387e-12, 4.19677e-13, 0.0, -1.40839e-17),
    2: (0.0, -8.76774e-06, 1.87831e-06, -9.33932e-08, 1.69119e-09, 1.00747e-13, -1.17847e-13, 0.0, 6.66865e-17),
    5: (0.0, -2.30678e-06, -4.9961e-07, 5.30881e-09, -1.10262e-09, 7.37703e-11, -8.25932e-13, 0.0, -5.90196e-17),
    6: (0.0, -8.87462e-06, -8.88655e-07, -1.33587e-07, 2.85493e-09, 1.38636e-11, -6.06054e-13, 0.0, 2.7937e-17),
    7: (0.0, -6.1864e-06, -3.71957e-06, 1.82565e-07, -9.30718e-09, 4.28082e-11, 3.33172e-12, 0.0, -4.98459e-16),
    8: (0.0, -4.83849e-05, 3.39259e-06, -1.09831e-07, -9.75855e-10, -9.38666e-12, 2.11516e-12, 0.0, -2.47364e-16),
    9: (0.0, -0.000334528, 2.58582e-05, -9.20688e-07, 6.73642e-09, 5.74517e-12, 5.9336e-12, 0.0, -3.0779e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (81.583, 6.5, 1.49383),  # 1
    (126.617, 13.9, None),
    (154.637, 21.0, 1.59142),
    (-96.571, 1.02, None),
    (184.87, 10.5, 1.49383),  # 5
    (211.081, 10.95, None),
    (-1347.357, 10.0, 1.49383),
    (-92.136, 28.85, None),
    (-47.322, 4.0, 1.49383),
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
