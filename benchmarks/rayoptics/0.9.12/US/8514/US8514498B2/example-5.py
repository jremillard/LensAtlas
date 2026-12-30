"""Zoom lens, 10 elements, 3.77 to 54.95 mm, f/1.66 to 2.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # entrance pupil diameter, d5, d11, d16, d19
    1: (2.27108, 0.5, 16.74, 7.86, 3.85),
    2: (6.21028, 10.04, 7.2, 4.14, 7.56),
    3: (18.6271, 16.14, 1.1, 8.63, 3.07),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    13: (-1.8004, 0.000313957, 0.0, 0.00010085, 0.0, -3.74248e-06, 0.0, 4.73495e-08, 0.0),
    14: (-31.9258, -3.73458e-05, 0.0, 4.79503e-05, 0.0, -3.1418e-06, 0.0, 4.89477e-08, 0.0),
    17: (2.4968, 0.0, -0.00034572, 0.0, 1.99827e-05, 0.0, -2.02421e-06, 0.0, 6.96083e-08),
}  # fmt: skip


def rows(d5, d11, d16, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (43.129, 0.95, 1.84666),  # 1
        (17.561, 4.52, 1.60311),
        (-1112.865, 0.17, None),
        (18.476, 2.77, 1.83481),
        (71.073, d5, None),  # 5
        (84.205, 0.55, 1.883),
        (6.143, 1.97, None),
        (-13.429, 0.55, 1.804),
        (8.273, 0.83, None),
        (10.689, 1.17, 2.14352),  # 10
        (34.396, d11, None),
        (0.0, 0.9, None),
        (7.357, 2.94, 1.58313),
        (-62.985, 0.13, None),
        (7.915, 0.55, 1.84666),  # 15
        (5.743, d16, None),
        (12.872, 2.84, 1.55332),
        (-6.735, 0.5, 1.84666),
        (-11.712, d19, None),
        (0.0, 1.86, 1.51633),  # 20
        (0.0, 4.06, None),  # 21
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
lens = build(table, epd=epd, angle=33.58)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
print(json.dumps(out))
