"""Zoom lens, 10 elements, 6.84 to 19.52 mm, f/4.01 to 5.61. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d6, d11, d14, d19, d21, d23
    1: (1.70574, 0.5, 4.931, 4.64, 4.003, 4.356, 0.613051),
    2: (2.49458, 2.484, 2.947, 2.894, 3.58, 6.525, 0.591321),
    3: (3.4795, 4.035, 1.397, 0.5, 2.0, 10.5, 0.618361),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -9.60158e-05, 1.72395e-06, -1.13804e-07, 2.0199e-09),
    6: (0.0, 0.000161581, 2.84909e-06, -2.2254e-07, 4.75485e-09),
    13: (0.0, 0.000778907, -3.78182e-05, 1.78935e-05, -1.64883e-06),
    14: (0.0, 0.000968317, -5.32543e-05, 2.27607e-05, -1.86224e-06),
    15: (0.0, -0.000262866, -5.04618e-06, -1.28224e-07, 1.55e-07),
    16: (0.0, 0.00042461, 4.38495e-05, -1.32002e-05, 1.35719e-06),
    20: (0.0, 0.000997729, 0.000143661, -2.00891e-05, 1.70862e-06),
    21: (0.0, 0.00118287, 0.00018481, -2.59074e-05, 2.48461e-06),
}  # fmt: skip


def rows(d6, d11, d14, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (-31.051, 0.6, 1.94595),  # 1
        (38.191, 0.57, None),
        (0.0, 7.25, 1.84666),
        (0.0, 0.2, None),
        (11.772, 2.68, 1.80139),  # 5
        (-15.869, d6, None),
        (-17.08, 0.5, 1.90366),
        (9.873, 0.75, None),
        (-16.08, 0.5, 1.72916),
        (5.89, 1.21, 1.94595),  # 10
        (19.71, d11, None),
        (0.0, 0.94, None),
        (12.112, 1.28, 1.6935),
        (103.878, d14, None),
        (7.244, 2.79, 1.58332),  # 15
        (-20.372, 0.66, None),
        (153.686, 0.55, 1.90366),
        (5.506, 1.85, 1.497),
        (-8.596, d19, None),
        (-143.316, 1.67, 1.53048),  # 20
        (11.262, d21, None),
        (0.0, 1.2, 1.51633),
        (0.0, d23, None),  # 23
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
lens = build(table, epd=epd, angle=29.7)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
