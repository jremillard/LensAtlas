"""Viewfinder, angular magnification 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, -9.9392e-05, -9.5172e-07),
    5: (0.6227, 0.00090365, -3.7762e-06),
    7: (0.0, -0.00027618, 9.5921e-07),
    9: (0.0, -6.9141e-05, -5.4148e-07),
    15: (0.0, -0.00011126, 1.2111e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 1.5, 1.49176),  # 1
    (0.0, 1.4, None),
    (28.41, 2.148, 1.49176),
    (-18.025, 4.095, None),
    (-8.417, 1.067, 1.58547),  # 5
    (10.997, 11.799, None),
    (19.119, 5.523, 1.49176),
    (-10.325, 19.843, None),
    (12.105, 8.46, 1.49176),
    (0.0, 0.8, 1.51633),  # 10
    (0.0, 7.757, 1.49176),
    (0.0, 0.5, None),
    (0.0, 17.3, 1.49176),
    (0.0, 1.2, None),
    (25.516, 1.808, 1.49176),  # 15
    (-15.526, 1.2, None),
    (0.0, 1.5, 1.49176),
    (0.0, 0.0, None),  # 18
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
out["fe"] = focal_length(build(ROWS[6:12], first=7))
out["dioptre"] = None  # this program cannot calculate it
print(json.dumps(out))
