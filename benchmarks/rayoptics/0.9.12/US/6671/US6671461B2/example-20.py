"""Zoom viewfinder with a picture inside, 7 elements, 0.557 to 2.023 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (11.8115, 1.0094, 7.786),
    2: (7.0078, 6.6799, 4.6744),
    3: (2.9081, 14.3532, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.307, -5.42129e-05, 2.66433e-06, -1.96586e-08),
    3: (-0.2445, -0.000333944, 3.11379e-07, -1.6475e-08),
    6: (-0.065, -0.000531385, 4.9935e-06, -6.09994e-08),
    8: (0.1673, 0.000210857, 1.83918e-07, 3.12747e-08),
    12: (0.0, -0.00145924, 1.59291e-05, 0.0),
    14: (0.0, 7.0302e-05, 4.8924e-07, 0.0),
    15: (0.0, 8.28668e-05, 3.99233e-07, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (59.2465, 1.0, 1.58423),  # 1
        (8.331, d2, None),
        (8.3856, 4.1672, 1.49241),
        (-17.8798, d4, None),
        (-13.7008, 0.7, 1.58423),  # 5
        (8.6409, d6, None),
        (11.7739, 9.8661, 1.52542),
        (-29.5195, 1.0, None),
        (15.0708, 22.3752, 1.52542),
        (-416.8001, 2.041, None),  # 10
        (0.0, 2.434, None),
        (15.7244, 18.3578, 1.52542),
        (-20.5538, 1.2739, None),
        (30.8079, 3.4263, 1.52542),
        (-24.2754, 15.7651, None),  # 15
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
out["objective_1"] = focal_length(build(table[0:10], first=1))
table = rows(*POSITIONS[2])
out["objective_2"] = focal_length(build(table[0:10], first=1))
table = rows(*POSITIONS[3])
out["objective_3"] = focal_length(build(table[0:10], first=1))
out["angular_magnification_1"] = None  # this program cannot calculate it
out["fe"] = None  # this program cannot calculate it
out["angular_magnification_2"] = None  # this program cannot calculate it
out["angular_magnification_3"] = None  # this program cannot calculate it
print(json.dumps(out))
