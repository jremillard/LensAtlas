"""Zoom viewfinder with a picture inside, 8 elements, 0.743 to 2.076 times. RayOptics 0.9.12.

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
    1: (9.1388, 4.9642, 6.6307),
    2: (7.1293, 8.4021, 5.201),
    3: (3.3607, 16.3723, 0.9994),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.295, -2.88906e-05, 1.8191e-07, -1.52765e-09),
    3: (-0.2463, -0.000112182, -6.22353e-07, 2.82153e-09),
    4: (-0.0226, 8.40588e-05, -7.72274e-07, 6.21797e-09),
    5: (0.2122, 0.00104005, -6.22976e-05, 1.48889e-06),
    6: (-0.0428, 0.00042051, -5.35363e-05, 1.24406e-06),
    8: (0.1561, 0.00027862, -1.75114e-06, 1.84964e-08),
    9: (0.0138, 7.75842e-05, -2.54066e-06, 0.0),
    12: (0.0, -0.00119998, 1.07234e-05, 0.0),
    16: (0.0, 1.54561e-05, 6.06156e-08, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (75.9203, 1.0, 1.58423),  # 1
        (10.085, d2, None),
        (10.2485, 4.2776, 1.52542),
        (-21.9093, d4, None),
        (-10.0501, 1.0, 1.58425),  # 5
        (10.3501, d6, None),
        (11.5799, 9.9, 1.52542),
        (-21.8697, 0.5, None),
        (15.836, 22.6385, 1.52542),
        (0.0, 2.1715, None),  # 10
        (0.0, 2.55, None),
        (18.8734, 15.56, 1.52542),
        (-20.0934, 1.75, None),
        (36.0448, 5.3393, 1.52542),
        (-13.2074, 1.0, 1.58423),  # 15
        (-18.5585, 17.0491, None),  # 16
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
