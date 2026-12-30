"""Zoom viewfinder, angular magnification 0.4 to 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6, d8
    1: (9.112, 6.151, 2.534, 0.8),
    2: (2.438, 6.494, 7.772, 1.894),
    3: (0.8, 0.8, 14.443, 2.556),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00047304, -1.5521e-05, -4.7525e-07),
    4: (0.0, 0.0011895, 3.8376e-05, 1.0896e-06),
    5: (0.0, -0.00033274, 2.955e-06, -2.5211e-07),
    7: (0.4227, -0.00016225, -6.9102e-06, 4.2265e-07),
    14: (8.8576, 0.00010586, -6.8625e-08, 8.7465e-09),
}  # fmt: skip


def rows(d2, d4, d6, d8):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-13.509, 1.0, 1.58423),  # 1
        (7.82, d2, None),
        (5.553, 2.5, 1.49241),
        (18.121, d4, None),
        (10.154, 2.5, 1.49241),  # 5
        (-12.697, d6, None),
        (-13.158, 1.0, 1.58423),
        (-298.71, d8, None),
        (0.0, 13.0, 1.5254),
        (0.0, 1.0, None),  # 10
        (11.788, 29.5, 1.5254),
        (0.0, 1.1, None),
        (13.977, 3.0, 1.49241),
        (-36.939, 17.0, None),
        (0.0, 0.0, None),  # 15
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
out["fo_1"] = focal_length(build(table[0:8], first=1))
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
out["fo_2"] = focal_length(build(table[0:8], first=1))
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
out["fo_3"] = focal_length(build(table[0:8], first=1))
print(json.dumps(out))
