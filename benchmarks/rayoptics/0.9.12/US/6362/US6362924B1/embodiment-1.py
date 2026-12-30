"""Zoom viewfinder, angular magnification 0.41 to 1.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (12.4992, 1.0128, 8.5638),
    2: (4.4936, 10.0444, 7.5378),
    3: (0.2436, 0.6956, 21.1132),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.078855, 0.00014534, -1.5922e-07, -2.8949e-11, -3.5616e-15),
    4: (-0.112712, 0.00032601, 8.2009e-06, -3.0989e-07, 3.0648e-09),
    5: (-0.262877, 7.4672e-06, -5.3242e-07, -7.9391e-11, -9.302e-15),
    8: (-1.537412, -0.00013307, 1.5166e-06, 1.1678e-08, -1.3903e-09),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-10.078, 0.8, 1.58364),  # 1
        (43.9042, d2, None),
        (15.5381, 2.5, 1.49023),
        (-8.2847, d4, None),
        (7.5501, 4.5608, 1.49023),  # 5
        (6.4093, d6, None),
        (12.8, 26.8, 1.49023),
        (-8.985, 16.0, None),
        (0.0, 0.0, None),  # 9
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
out["fo_1"] = focal_length(build(table[0:6], first=1))
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
out["fo_2"] = focal_length(build(table[0:6], first=1))
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
out["fo_3"] = focal_length(build(table[0:6], first=1))
print(json.dumps(out))
