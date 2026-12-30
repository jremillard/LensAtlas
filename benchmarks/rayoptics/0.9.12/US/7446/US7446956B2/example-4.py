"""Zoom lens, 7 elements, 4.81 to 16.5 mm, f/2.92 to 5.67. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d4, d12, d16
    1: (1.20251, 15.99055, 5.19942, 0.52497),
    2: (2.20001, 7.0129, 10.17688, 0.524859),
    3: (4.12501, 1.96231, 19.78252, 0.524437),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.85, 0.00019105, 5.5418e-06, -1.6035e-07, 2.3279e-09),
    3: (0.83, -3.1485e-05, 0.0, 0.0, 0.0),
    6: (-0.577, 1.4738e-05, 0.0, 0.0, 0.0),
    13: (0.5525, -9.6634e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (58.0, 1.1, 1.8208),  # 1
        (4.6965, 2.45, None),
        (10.8719, 1.75, 1.9068),
        (28.4117, d4, None),
        (0.0, 0.4, None),  # 5
        (5.8878, 1.6, 1.6935),
        (177.6627, 0.3, None),
        (9.8962, 1.75, 1.816),
        (-11.1646, 0.6, 1.90366),
        (4.3404, 0.7, None),  # 10
        (11.7963, 1.3, 1.60738),
        (-28.0907, d12, None),
        (9.7, 1.7, 1.49782),
        (49.4505, 3.00784, None),
        (0.0, 0.5, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
lens = build(table, epd=epd, angle=38.7)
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
