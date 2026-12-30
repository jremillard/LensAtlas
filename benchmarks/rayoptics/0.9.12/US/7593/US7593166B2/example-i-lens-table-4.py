"""Zoom lens, 7 elements, 4.75 to 16.623 mm, f/2.89 to 5.88. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d4, d11, d13, d15
    1: (1.64492, 13.7768, 2.7747, 4.2182, 0.891844),
    2: (2.25848, 5.7107, 8.5814, 3.7151, 0.869692),
    3: (2.8263, 1.356, 18.4868, 2.4331, 0.88796),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.65953, 0.00230407, -7.27546e-05, 2.5741e-06, -7.70188e-08, 1.82432e-09, -1.19096e-11),
    3: (0.0, 0.0001087, -1.27248e-05, 3.93223e-07, -6.10505e-09, -7.18248e-11, 9.95377e-12),
    6: (-0.225155, -0.000298075, 5.33405e-06, -1.23773e-06, 2.34913e-08, 0.0, 0.0),
    12: (0.0, 0.000179016, -1.52889e-05, 6.51122e-07, 0.0, 0.0, 0.0),
    13: (0.0, 0.000532531, -4.17758e-05, 2.66353e-06, -9.39823e-08, 1.8634e-09, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (42.42437, 1.0, 1.90366),  # 1
        (4.89776, 1.1847, None),
        (8.0891, 1.6, 2.14),
        (16.88754, d4, None),
        (0.0, 0.35, None),  # 5
        (4.65929, 2.1, 1.883),
        (-24.62172, 0.4, 1.80518),
        (3.94896, 0.4769, None),
        (19.29167, 0.4, 1.847),
        (14.65353, 1.1441, 1.66651),  # 10
        (-14.06101, d11, None),
        (18.75724, 1.52, 1.68863),
        (-27.55419, d13, None),
        (0.0, 0.78, 1.5168),
        (0.0, d15, None),  # 15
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
lens = build(table, epd=epd, angle=38.2028)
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
