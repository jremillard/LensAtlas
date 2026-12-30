"""Zoom viewfinder, angular magnification 0.4 to 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (9.827, 4.319, 4.467),
    2: (2.805, 6.012, 9.795),
    3: (0.8, 0.8, 17.014),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00040966, -7.0073e-06, -9.6883e-08),
    4: (5.8567, 0.00011218, 2.8756e-06, 1.4969e-07),
    5: (0.0, -0.00032893, -5.1321e-07, -1.6715e-08),
    7: (1.9537, -1.2601e-05, 2.8742e-05, 0.0),
    11: (0.2952, 0.00014628, 5.1635e-06, 0.0),
    12: (3.4032, 0.00027379, 6.8191e-06, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-13.899, 1.0, 1.58423),  # 1
        (7.756, d2, None),
        (10.337, 2.0, 1.49241),
        (-43.636, d4, None),
        (10.203, 2.6, 1.49241),  # 5
        (-13.386, d6, None),
        (-8.642, 13.0, 1.5254),
        (0.0, 1.0, None),
        (13.746, 29.5, 1.5254),
        (0.0, 1.0, None),  # 10
        (13.954, 3.5, 1.49241),
        (-36.629, 17.0, None),
        (0.0, 0.0, None),  # 13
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


def angular_magnification(opm):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    ray = opm["analysis_results"]["parax_data"].pr_ray
    return abs(float(ray[-2][1]) / float(ray[0][1]))


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["gamma_1"] = angular_magnification(lens)
out["f1"] = focal_length(build(table[0:2], first=1))
out["f3"] = focal_length(build(table[4:6], first=5))
out["fo_1"] = focal_length(build(table[0:7], first=1))
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
out["fo_2"] = focal_length(build(table[0:7], first=1))
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
out["fo_3"] = focal_length(build(table[0:7], first=1))
print(json.dumps(out))
