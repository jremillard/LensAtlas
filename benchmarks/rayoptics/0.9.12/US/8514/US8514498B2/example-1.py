"""Zoom lens, 10 elements, 3.82 to 44.2 mm, f/1.66 to 2.59. RayOptics 0.9.12.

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
    1: (2.3012, 0.5, 15.74, 6.55, 3.54),
    2: (6.06699, 9.43, 6.81, 3.48, 6.6),
    3: (17.0656, 15.14, 1.1, 6.59, 3.49),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    13: (-1.59514, 0.000275629, 0.0, 9.42978e-05, 0.0, -4.41243e-06, 0.0, 6.41615e-08, 0.0),
    14: (-96.2756, -3.00943e-05, 0.0, 3.69027e-05, 0.0, -3.82587e-06, 0.0, 7.15431e-08, 0.0),
    17: (0.385078, 0.0, -0.000260194, 0.0, 2.39315e-05, 0.0, -2.4222e-06, 0.0, 9.16438e-08),
}  # fmt: skip


def rows(d5, d11, d16, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (66.001, 0.95, 1.84666),  # 1
        (18.685, 4.7, 1.63854),
        (-114.064, 0.17, None),
        (17.467, 2.55, 1.83481),
        (57.96, d5, None),  # 5
        (56.26, 0.55, 1.883),
        (6.522, 1.78, None),
        (-13.053, 0.55, 1.7725),
        (7.582, 0.86, None),
        (9.936, 1.28, 1.94595),  # 10
        (39.954, d11, None),
        (0.0, 0.9, None),
        (7.121, 3.02, 1.58313),
        (-61.804, 0.13, None),
        (7.812, 0.55, 1.84666),  # 15
        (5.584, d16, None),
        (12.076, 2.8, 1.55332),
        (-6.753, 0.5, 1.84666),
        (-11.481, d19, None),
        (0.0, 1.86, 1.51633),  # 20
        (0.0, 4.07, None),  # 21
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
lens = build(table, epd=epd, angle=33.23)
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
