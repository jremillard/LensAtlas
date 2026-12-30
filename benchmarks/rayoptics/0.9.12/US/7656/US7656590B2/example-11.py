"""Zoom lens, 6 elements, 8.16 to 23.51 mm, f/2.88 to 5.56. RayOptics 0.9.12.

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
    1: (2.83333, 13.27, 1.59, 2.36, 4.15),
    2: (3.17221, 9.74, 4.53, 1.96, 3.61),
    3: (3.54233, 6.63, 7.88, 1.04, 3.37),
    4: (3.90497, 4.15, 8.34, 4.72, 3.01),
    5: (4.22842, 2.27, 10.06, 7.2, 2.85),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.122, -3.61952e-05, 1.00973e-05, -2.32003e-07, 2.09996e-09),
    2: (0.97, -0.00024691, 1.48213e-05, -2.65313e-07, 0.0),
    3: (0.0, -8.54922e-05, 1.65424e-05, -3.97467e-07, 4.80196e-09),
    5: (-1.838, 0.000872041, 1.55077e-05, -5.16964e-06, 5.97515e-07),
    6: (0.0, 0.000466902, 5.33655e-06, -4.2997e-06, 6.58448e-07),
    10: (0.0, 0.000183567, -1.58925e-05, 5.62901e-07, -1.12511e-08),
    12: (-6.584, -0.000537999, 1.01657e-05, -1.17559e-07, 5.95227e-10),
}  # fmt: skip


def rows(d3, d8, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-15.671, 0.7, 1.58313),  # 1
        (14.047, 0.7, 1.63387),
        (35.585, d3, None),
        (0.0, 0.0, None),
        (5.496, 1.57, 1.7432),  # 5
        (-35.657, 0.15, None),
        (8.705, 1.82, 1.92286),
        (3.746, d8, None),
        (80.0, 0.8, 1.52542),
        (29.136, d10, None),  # 10
        (-419.759, 2.2, 1.7432),
        (-10.902, d12, None),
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
lens = build(table, epd=epd, angle=32.19)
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
