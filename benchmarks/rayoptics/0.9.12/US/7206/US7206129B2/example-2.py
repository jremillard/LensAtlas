"""Zoom viewfinder, 6 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (4.83, 0.63, 5.43),
    2: (0.8, 9.21, 0.88),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.12, 0.000685, 1.17e-05, -1.46e-06, 3.71e-08),
    3: (-0.51, -0.00115, -1.05e-05, 7.53e-07, 6.54e-10),
    5: (-1.37, -0.00453, -9.9e-05, -9.25e-05, 3.58e-05),
    6: (1.19, -0.00835, 0.000159, -6.44e-05, 1.13e-05),
    7: (-0.36, 0.000542, -4.32e-05, 1.43e-05, -1.34e-07),
    8: (-1.5, 0.00205, 6.69e-05, -1.29e-06, 1.58e-06),
    14: (1.0, 0.000294, 7.14e-06, -8.48e-07, 5.56e-08),
    15: (-9.1, 0.0004, 1.28e-06, -1.45e-07, 3.93e-08),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-27.225, 1.01, 1.52542),  # 1
        (7.459, d2, None),
        (5.114, 2.4, 1.49236),
        (-11.782, d4, None),
        (-6.753, 0.85, 1.49236),  # 5
        (4.693, d6, None),
        (5.383, 2.65, 1.52542),
        (-9.102, 0.5, None),
        (0.0, 12.1, 1.52542),
        (0.0, 2.18, None),  # 10
        (0.0, 0.0, None),
        (14.533, 27.9, 1.52542),
        (0.0, 0.95, None),
        (14.717, 1.8, 1.49236),
        (-28.483, 15.5, None),  # 15
        (0.0, 0.0, None),  # 16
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
out["f_objective_1"] = focal_length(build(table[0:10], first=1))
table = rows(*POSITIONS[2])
out["f_objective_2"] = focal_length(build(table[0:10], first=1))
out["magnification_1"] = None  # this program cannot calculate it
out["magnification_2"] = None  # this program cannot calculate it
print(json.dumps(out))
