"""Zoom lens, 6 elements, 8.14 to 23.52 mm, f/2.88 to 5.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4

POSITIONS = {  # entrance pupil diameter, d3, d8, d10, d12
    1: (2.82639, 13.36, 1.58, 2.33, 4.38),
    2: (3.15758, 9.92, 4.13, 2.29, 3.81),
    3: (3.49086, 7.08, 6.12, 3.1, 3.41),
    4: (3.90713, 4.25, 8.16, 4.91, 3.21),
    5: (4.25316, 2.28, 10.54, 6.6, 3.15),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.208, 1.45834e-05, 9.31907e-06, -2.35085e-07, 2.17381e-09),
    2: (-3.058, -9.88721e-05, 2.22517e-05, -4.94745e-07, 0.0),
    3: (0.0, -2.95854e-05, 1.64938e-05, -4.19469e-07, 4.62753e-09),
    5: (-1.749, 0.000663921, -1.17196e-05, -1.16625e-06, 3.08705e-08),
    6: (0.0, 0.000337846, -2.69871e-05, 0.0, 0.0),
    10: (0.0, 6.52998e-05, 3.66885e-07, -4.92201e-07, 1.40308e-08),
    12: (-5.146, -0.000275156, 1.08356e-06, 4.53615e-08, -5.01467e-10),
}  # fmt: skip


def rows(d3, d8, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-14.992, 0.7, 1.58313),  # 1
        (13.949, 0.7, 1.63387),
        (37.831, d3, None),
        (0.0, 0.0, None),
        (5.607, 1.58, 1.7432),  # 5
        (-32.147, 0.15, None),
        (8.542, 1.77, 1.92286),
        (3.77, d8, None),
        (80.0, 0.8, 1.52542),
        (22.579, d10, None),  # 10
        (195.714, 2.22, 1.7432),
        (-11.538, d12, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, 0.5, None),  # 16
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[11:-1])
lens = build(table, epd=epd, angle=32.225)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
epd, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
