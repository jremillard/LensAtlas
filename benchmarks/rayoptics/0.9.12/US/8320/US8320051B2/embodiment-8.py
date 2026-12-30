"""Zoom lens, 11 elements, 6.5037 to 24.5107 mm, f/3.64192 to 6.10732. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # entrance pupil diameter, d6, d11, d16, d20, d26
    1: (1.78579, 0.5, 8.3986, 8.6584, 1.2834, 2.605147),
    2: (3.08642, 4.8482, 4.0504, 5.7544, 4.1873, 2.609238),
    3: (4.01333, 8.1986, 0.7, 3.1926, 6.7491, 2.652813),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -0.000145356, 6.00023e-06, -1.82799e-07, 2.23415e-09, 0.0),
    6: (0.0, -7.81843e-05, 7.59466e-06, -2.52496e-07, 3.40061e-09, 0.0),
    12: (-1.11379, 0.000182841, -4.60969e-05, 9.81313e-06, -9.1101e-07, 3.09544e-08),
    17: (0.0, -3.9746e-05, -2.39801e-05, -3.10451e-07, 1.15424e-09, 0.0),
    19: (0.0, -0.00161975, 0.000222811, -1.19271e-05, 2.81182e-07, 0.0),
    20: (0.0, -0.000860357, 0.000242245, -1.32293e-05, 2.51915e-07, 0.0),
    23: (0.0, -0.00154234, 6.91374e-05, -3.65492e-06, 3.45697e-08, 0.0),
    24: (0.0, -0.00208667, 0.00012493, -6.70979e-06, 1.08204e-07, 0.0),
}  # fmt: skip


def rows(d6, d11, d16, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (14.5092, 0.52, 1.92084),  # 1
        (8.3044, 2.83, None),
        (0.0, 8.6, 1.84666),
        (0.0, 0.3, None),
        (14.2509, 2.7184, 1.61255),  # 5
        (-15.6608, d6, None),
        (-27.8521, 0.4, 1.883),
        (9.7482, 1.0539, None),
        (-13.8199, 0.4, 1.75535),
        (10.5631, 0.9902, 1.94595),  # 10
        (89.0088, d11, None),
        (8.57, 0.7, 1.6074),
        (7.84, 0.7, None),
        (10.7461, 1.2, 1.5441),
        (-42.4541, 0.3, None),  # 15
        (0.0, d16, None),
        (7.3949, 2.9719, 1.497),
        (-10.3949, 0.3041, None),
        (351.4498, 0.6, 1.6074),
        (10.7098, d20, None),  # 20
        (0.0, 0.4, 1.90331),
        (17.005, 5.4552, None),
        (7.0203, 1.9804, 1.5441),
        (12.5048, 4.4415, None),
        (0.0, 0.9, 1.5168),  # 25
        (0.0, d26, None),  # 26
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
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
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=33.618)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
