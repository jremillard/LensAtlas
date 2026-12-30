"""Zoom viewfinder, angular magnification 0.39 to 0.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (6.616, 0.0),
    2: (3.524, 2.404),
    3: (1.295, 5.647),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.0026437, -8.3639e-05, -9.7824e-06, 6.7879e-08),
    4: (0.0, -0.00026296, -6.2017e-05, -3.6509e-06, 2.622e-07),
    9: (0.0, -0.00010735, 1.1374e-06, -3.5545e-08, 0.0),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-13.4984, 0.8, 1.58423),  # 1
        (12.8856, d2, None),
        (19.3414, 3.47, 1.49236),
        (-5.0133, d4, None),
        (0.0, 14.375, None),  # 5
        (0.0, 0.0, None),
        (9.3858, 31.0, 1.52542),
        (0.0, 0.5, None),
        (13.5064, 2.1, 1.49236),
        (-48.4441, 15.0, None),  # 10
        (0.0, 0.0, None),  # 11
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
out["fn"] = focal_length(build(table[0:2], first=1))
out["fp"] = focal_length(build(table[2:4], first=3))
out["fe"] = focal_length(build(table[4:10], first=5))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
