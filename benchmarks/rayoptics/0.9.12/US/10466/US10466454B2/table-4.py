"""Zoom lens, 12 elements, 18.5 to 53.5 mm, f/3.57 to 5.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # entrance pupil diameter, d3, d9, d21, d23
    1: (5.18498, 1.0, 14.194, 1.346, 17.386065),
    2: (7.24702, 12.968, 5.413, 1.617, 27.445539),
    3: (9.14374, 22.438, 1.0, 2.481, 37.949518),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -1.31511e-05, -1.12654e-07, 7.35232e-10, -2.69203e-12),
    20: (0.0, -0.000169994, -2.07858e-06, 6.76235e-09, -8.84176e-10),
}  # fmt: skip


def rows(d3, d9, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (67.912, 1.5, 1.83481),  # 1
        (44.077, 4.405, 1.59319),
        (-288.5, d3, None),
        (33.454, 1.2, 1.83481),
        (10.199, 4.749, None),  # 5
        (-36.627, 1.0, 1.71999),
        (36.778, 0.404, None),
        (19.164, 2.419, 1.84666),
        (95.617, d9, None),
        (89.31, 1.766, 1.603),  # 10
        (-30.641, 3.342, None),
        (0.0, 2.0, None),
        (9.587, 3.001, 1.61272),
        (-1767.044, 1.0, 1.84666),
        (20.932, 2.301, None),  # 15
        (151.332, 1.699, 1.49782),
        (24.318, 1.805, None),
        (16.814, 3.077, 1.5186),
        (-24.653, 1.282, None),
        (-12.479, 1.0, 1.90265),  # 20
        (194.68, d21, None),
        (41.253, 2.502, 1.84666),
        (-90.972, d23, None),  # 23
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
lens = build(table, epd=epd, angle=39.495)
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
