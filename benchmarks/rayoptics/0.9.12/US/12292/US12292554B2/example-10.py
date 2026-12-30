"""Zoom lens, 18 elements, 8.393 to 257.352 mm, f/1.97 to 4.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # entrance pupil diameter, object distance, d6, d8, d15, d24, d29
    1: (4.26041, 1e10, 1.149, 1.361, 72.857, 22.718, 4.546),
    2: (58.9886, 1e10, 24.612, 49.41, 1.346, 25.958, 1.306),
    3: (64.1776, 1781.043, 24.612, 49.41, 1.346, 10.545, 16.719),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    28: (0.0, -8.7410699e-06, 5.5803004e-08, -4.3137006e-08, -1.3089675e-10, -1.8027427e-11, -6.0094365e-12, -3.6570927e-13, -1.093103e-14, -3.584379e-16, 5.6484672e-17, -8.8294834e-18, 8.0119813e-20, -5.9815102e-20, 4.2624657e-21, 3.6652478e-22, -6.2125834e-23, -6.7909421e-25),
    29: (0.0, 4.3417459e-06, 2.2520574e-08, -3.3978749e-08, -9.3018565e-10, 3.7468118e-11, -6.3993858e-12, -1.0277614e-13, -2.1847291e-14, -1.7893542e-16, 6.1089583e-18, 2.0427358e-18, 2.3257042e-19, -4.0121126e-20, -2.4619747e-21, -1.8728471e-22, 1.1791454e-23, -1.1768297e-25),
}  # fmt: skip


def rows(d6, d8, d15, d24, d29):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (120.37862, 2.28, 1.99579),  # 1
        (73.45361, 1.0, None),
        (74.94699, 11.459, 1.43875),
        (-1054.15624, 0.12, None),
        (78.51166, 5.493, 1.86828),  # 5
        (168.27453, d6, None),
        (65.2705, 5.71, 1.44302),
        (310.90826, d8, None),
        (82.42172, 1.0, 2.08404),
        (13.15796, 7.438, None),  # 10
        (-67.89262, 6.783, 2.01594),
        (-15.54364, 1.171, 1.90569),
        (45.37671, 0.154, None),
        (22.21241, 4.796, 1.46176),
        (194.09242, d15, None),  # 15
        (0.0, 1.255, None),
        (59.60167, 4.0, 1.85721),
        (-85.7171, 2.009, 1.74985),
        (49.73964, 1.45, None),
        (57.21825, 8.111, 1.50121),  # 20
        (-81.20604, 1.399, None),
        (65.19845, 5.134, 1.4975),
        (-41.06954, 4.058, 1.77626),
        (89.45376, d24, None),
        (83.80228, 6.21, 1.50121),  # 25
        (-24.00162, 0.891, 1.79104),
        (-114.57453, 0.12, None),
        (57.54835, 7.769, 1.58313),
        (-28.8659, d29, None),
        (-34.83496, 1.1, 1.79237),  # 30
        (28.14969, 7.408, 1.53356),
        (-23.27359, 2.0, None),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, 5.822, None),  # 35
    ]


def build(table, epd=1.0, angle=0.0, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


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
epd, distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=33.3)
out["ih_1"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=1.1)
out["ih_2"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
lens = build(table, epd=epd, distance=distance)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=1.1)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
