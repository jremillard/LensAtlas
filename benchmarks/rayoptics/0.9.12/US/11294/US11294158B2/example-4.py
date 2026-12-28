"""US11294158B2/example-4: zoom lens, 26 elements, 80.026 to 241.679 mm, f/2.75 to 3.31. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d15, d23, d28, d34
    1: (80.026, 2.75, 16.3, 1.55, 31.743, 25.144, 13.94),
    2: (241.679, 3.31, 5.3, 61.664, 1.399, 5.344, 3.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 5.5208061e-08, -1.0072006e-12, 1.8425175e-15, -3.4323967e-19, -2.2370932e-23),
    14: (0.0, -9.4799847e-08, 1.3863543e-12, -1.1762874e-14, 4.6800143e-18, -9.5196151e-22),
}  # fmt: skip


def rows(d15, d23, d28, d34):
    """Surfaces 1 to 47: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (649.99488, 2.9, (1.48749, 70.24)),  # 1
        (93.22164, 1.101, None),
        (90.29764, 8.359, (1.84666, 23.88)),
        (218.54936, 6.549, None),
        (-350.14459, 2.5, (1.90265, 35.77)),  # 5
        (173.74632, 3.299, None),
        (191.08646, 10.493, (1.53775, 74.7)),
        (-183.48858, 0.12, None),
        (145.56773, 2.46, (1.80518, 25.46)),
        (110.93434, 21.737, None),  # 10
        (109.30382, 2.5, (1.84666, 23.8)),
        (76.69036, 13.116, (1.437, 95.1)),
        (-1270.71582, 0.12, None),
        (79.71062, 9.784, (1.53775, 74.7)),
        (519.34539, d15, None),  # 15
        (77.67278, 7.65, (1.7495, 35.33)),
        (-93.00427, 0.91, (1.497, 81.54)),
        (64.20065, 4.041, None),
        (-1624.45869, 0.81, (1.72916, 54.68)),
        (37.87836, 3.239, (1.75211, 25.05)),  # 20
        (58.71926, 6.636, None),
        (-50.05408, 1.0, (1.816, 46.62)),
        (179.37103, d23, None),
        (273.09662, 3.787, (1.8485, 43.79)),
        (-126.10415, 0.12, None),  # 25
        (420.89807, 4.481, (1.53775, 74.7)),
        (-83.74654, 1.31, (1.84661, 23.88)),
        (-263.60224, d28, None),
        (0.0, 1.314, None),  # 29: stop
        (135.56229, 3.431, (1.59282, 68.62)),  # 30
        (-383.52658, 0.12, None),
        (61.16572, 9.188, (1.53775, 74.7)),
        (-57.65053, 0.8, (1.90043, 37.37)),
        (124.22061, d34, None),
        (59.9314, 1.2, (1.59349, 67)),  # 35
        (47.1985, 8.015, (1.5927, 35.31)),
        (-124.50526, 1.997, None),
        (48.17573, 6.274, (1.53775, 74.7)),
        (-439.4158, 0.7, (1.8707, 40.73)),
        (37.26081, 4.154, None),  # 40
        (683.19786, 4.179, (1.5186, 69.89)),
        (-64.94934, 22.526, None),
        (-34.57507, 0.81, (1.55032, 75.5)),
        (192.15057, 3.324, (1.84661, 23.88)),
        (-120.2917, 2.0, None),  # 45
        (0.0, 2.62, (1.5168, 64.2)),
        (0.0, 40.105, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
