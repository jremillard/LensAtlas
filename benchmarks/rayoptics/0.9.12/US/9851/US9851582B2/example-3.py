"""Zoom lens, 12 elements, 10.82 to 50.14 mm, f/2.06 to 2.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d13, d14, d22, d24
    1: (5.25243, 0.97, 19.99, 13.42, 5.73, 11.24),
    2: (10.2189, 11.85, 9.1, 4.44, 7.98, 17.97),
    3: (18.3663, 19.11, 1.85, 3.11, 5.88, 21.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-2.96251, 5.61609e-05, -1.4837e-07, 1.11808e-09, -1.64773e-14),
    16: (-39.8851, -7.23135e-06, 1.29213e-07, 2.28035e-10, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d22, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (54.772, 1.79, 1.85478),  # 1
        (30.857, 7.43, 1.497),
        (226.066, 0.17, None),
        (32.737, 5.61, 1.804),
        (150.152, d5, None),  # 5
        (299.071, 1.02, 1.83481),
        (12.332, 4.56, None),
        (-1004.015, 0.76, 1.6779),
        (32.378, 3.03, None),
        (-23.635, 1.81, 1.48749),  # 10
        (485.846, 0.17, None),
        (39.503, 2.03, 1.95906),
        (1587.304, d13, None),
        (0.0, d14, None),
        (16.911, 5.5, 1.61272),  # 15
        (-55.232, 5.53, None),
        (37.723, 0.6, 1.80809),
        (14.941, 8.71, None),
        (24.258, 4.63, 1.49782),
        (-21.73, 0.93, None),  # 20
        (-18.52, 0.73, 1.78472),
        (-31.451, d22, None),
        (45.599, 2.27, 1.497),
        (-219.269, d24, None),
        (0.0, 2.78, 1.51633),  # 25
        (0.0, 1.0, None),  # 26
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
lens = build(table, epd=epd, angle=36.9)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
lens = build(table, epd=epd, angle=16.8)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
lens = build(table, epd=epd, angle=9.16)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
