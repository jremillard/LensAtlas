"""Zoom lens, 6 elements, 4.75 to 16.6234 mm, f/2.89092 to 6.01488. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d10, d12, d14
    1: (1.64308, 13.0581, 2.7747, 4.0755, 0.895776),
    2: (2.20297, 5.7304, 8.9965, 2.8996, 0.868872),
    3: (2.76371, 1.356, 18.0063, 1.1907, 0.906162),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.1479, 0.000584081, -1.59129e-05, 9.35039e-07, -1.00059e-09, -8.10532e-10, 1.45996e-11),
    3: (0.0, 0.000102754, -7.33764e-06, 2.78746e-07, 1.42049e-08, -9.12058e-10, 1.51972e-11),
    6: (-0.222393, -0.000344968, 4.67676e-06, -2.18334e-06, 1.50099e-07, 0.0, 0.0),
    11: (0.0, 0.000142464, -3.98955e-05, -5.82163e-07, 0.0, 0.0, 0.0),
    12: (0.0, 0.000502376, -4.01397e-05, -2.26263e-06, 1.08415e-07, -1.81695e-09, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (45.16232, 1.0, 2.0006),  # 1
        (5.19498, 1.2617, None),
        (9.00525, 1.6, 2.14),
        (22.62464, d4, None),
        (0.0, 0.35, None),  # 5
        (4.42304, 2.5, 1.80359),
        (-13.01458, 0.4, 1.80518),
        (3.87009, 0.4769, None),
        (15.94168, 1.1441, 1.7725),
        (-15.94168, d10, None),  # 10
        (34.991, 1.52, 1.66547),
        (-16.75451, d12, None),
        (0.0, 0.78, 1.5168),
        (0.0, d14, None),  # 14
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
lens = build(table, epd=epd, angle=38.207)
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
