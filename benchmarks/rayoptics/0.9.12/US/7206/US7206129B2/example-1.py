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
    1: (4.84, 0.73, 5.32),
    2: (0.82, 9.16, 0.91),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.04, 0.000644, 1.49e-05, -1.49e-06, 3.52e-08),
    3: (-0.5, -0.00117, -3.49e-06, -6.99e-07, 7.93e-08),
    5: (-1.51, -0.00338, -3.86e-05, -0.000151, 4.36e-05),
    6: (1.2, -0.00587, 7.38e-05, -6.03e-05, 1.2e-05),
    7: (-0.34, 0.000507, -7.42e-05, 1.46e-05, -9.79e-08),
    8: (-1.43, 0.00192, 7.01e-05, -7.59e-06, 1.74e-06),
    14: (0.87, 0.000337, 5.82e-06, -7.95e-07, 3.75e-08),
    15: (-8.85, 0.000439, 2.13e-06, -1.67e-07, 1.74e-08),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-28.919, 1.01, 1.52542),  # 1
        (7.431, d2, None),
        (5.033, 2.4, 1.49236),
        (-12.278, d4, None),
        (-5.662, 0.85, 1.49236),  # 5
        (5.222, d6, None),
        (5.507, 2.65, 1.52542),
        (-8.5, 0.5, None),
        (0.0, 12.1, 1.52542),
        (0.0, 2.18, None),  # 10
        (0.0, 0.0, None),
        (14.953, 27.9, 1.52542),
        (0.0, 0.95, None),
        (13.87, 1.8, 1.49236),
        (-32.698, 15.5, None),  # 15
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
