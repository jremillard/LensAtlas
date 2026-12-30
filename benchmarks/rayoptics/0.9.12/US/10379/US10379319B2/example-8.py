"""Zoom lens, 17 elements, 16.48 to 33.95 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # entrance pupil diameter, d8, d17, d21, d27, d29
    1: (4.12, 27.288, 2.0, 12.429, 2.468, 23.900924),
    2: (6.3025, 7.805, 7.042, 7.386, 15.455, 22.524329),
    3: (8.4875, 0.5, 8.304, 6.125, 34.496, 18.06912),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, 7.49847e-06, -4.72101e-09, 1.34426e-12, 7.77327e-16),
    2: (-0.9889, -2.39129e-05, 4.34446e-08, -4.32137e-11, 3.4493e-14),
    4: (0.0, 3.53137e-05, 6.7843e-09, -4.22471e-11, 4.95919e-14),
    9: (0.0, -4.89433e-06, -9.35308e-09, 0.0, 0.0),
    14: (0.0, -6.54457e-06, 5.07738e-09, -5.16352e-11, 2.09233e-13),
    24: (0.0, 2.08758e-06, 1.15759e-08, -7.2925e-11, 1.18188e-13),
    28: (0.0, 2.27203e-06, 1.20614e-09, 2.01555e-11, -4.0239e-14),
    29: (0.0, 6.109e-06, -4.88513e-09, 2.18415e-11, -3.91619e-14),
}  # fmt: skip


def rows(d8, d17, d21, d27, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (206.62948, 2.0, 1.8208),  # 1
        (22.78595, 5.394, None),
        (79.6093, 2.0, 1.90043),
        (28.62293, 12.227, None),
        (-36.79633, 2.0, 1.49782),  # 5
        (138.93269, 0.15, None),
        (59.13309, 5.614, 2.001),
        (-157.09491, d8, None),
        (78.52593, 8.74, 1.58313),
        (-18.33622, 1.5, 1.65844),  # 10
        (-31.62205, 0.32, None),
        (-53.95141, 1.5, 1.51742),
        (1642.722, 5.83, None),
        (56.55132, 1.5, 1.79504),
        (30.04155, 10.867, 1.48749),  # 15
        (-20.18962, 1.5, 1.68893),
        (-26.35355, d17, None),
        (0.0, 4.0, None),
        (-107.45547, 1.5, 1.744),
        (19.22984, 3.482, 1.80244),  # 20
        (51.40293, d21, None),
        (43.71137, 7.983, 1.49782),
        (-23.2735, 1.5, 1.88202),
        (-31.21137, 0.15, None),
        (71.81959, 1.5, 1.90043),  # 25
        (18.76437, 8.473, 1.49782),
        (145.8874, d27, None),
        (-135.0, 4.55, 1.7725),
        (-52.1564, d29, None),  # 29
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
lens = build(table, epd=epd, angle=54.0)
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
