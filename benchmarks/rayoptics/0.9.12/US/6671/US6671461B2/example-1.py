"""Zoom viewfinder with a picture inside, 7 elements, 0.536 to 2.075 times. RayOptics 0.9.12.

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
    1: (11.6242, 1.25, 7.8209),
    2: (7.1879, 8.2976, 5.2097),
    3: (3.4246, 16.2705, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.295, 2.10279e-06, -2.71836e-07, 1.45499e-09),
    3: (-0.261, -9.12395e-05, -3.93632e-07, -6.31136e-09),
    4: (-0.0224, 8.97235e-05, -4.73271e-07, -1.3781e-09),
    5: (0.2143, 0.000618253, -3.45137e-05, 7.99836e-07),
    6: (-0.0423, 1.66996e-06, -2.6086e-05, 6.01778e-07),
    8: (0.1568, 0.00022242, -1.28141e-06, 3.95727e-08),
    9: (0.014, -1.1194e-05, -1.42736e-06, 0.0),
    12: (0.0, -0.00119998, 1.07234e-05, 0.0),
    15: (0.0, 4.29178e-05, 1.34232e-07, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (83.6172, 1.0, 1.58423),  # 1
        (10.0913, d2, None),
        (10.3392, 4.3149, 1.52542),
        (-21.0217, d4, None),
        (-10.0239, 1.0, 1.58425),  # 5
        (10.3239, d6, None),
        (11.2869, 9.9, 1.52542),
        (-23.2085, 0.5, None),
        (15.7633, 22.5495, 1.52542),
        (0.0, 2.2605, None),  # 10
        (0.0, 2.55, None),
        (15.9503, 15.56, 1.52542),
        (-38.889, 1.75, None),
        (25.2612, 5.32, 1.52542),
        (-16.9795, 17.0491, None),  # 15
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
