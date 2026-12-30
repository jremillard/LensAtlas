"""Zoom lens, 10 elements, 1.2 to 1.89 mm, f/1.82 to 1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # entrance pupil diameter, d8, d20
    1: (0.659341, 11.26, 1.08),
    2: (0.783784, 7.35, 1.52),
    3: (0.994737, 3.12, 2.28),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.22377e-05, 1.82712e-08, 2.35765e-13, -3.37364e-24),
    2: (0.0, -3.44432e-05, -8.97572e-08, 1.41517e-19, 0.0),
    10: (0.0, -0.000400476, 4.07202e-05, -5.55171e-07, 0.0),
    11: (0.0, 0.000169071, 1.97421e-05, 9.49605e-07, 0.0),
    19: (0.0, -9.82864e-05, 0.000123428, -2.57281e-06, 0.0),
    20: (0.0, 0.00147848, 0.000180671, 8.11635e-07, -9.10725e-10),
}  # fmt: skip


def rows(d8, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (35.606, 1.6, 1.6935),  # 1
        (11.925, 2.92, None),
        (27.17, 2.1, 1.883),
        (4.368, 3.33, None),
        (-12.781, 5.6, 1.9591),  # 5
        (-10.567, 0.25, None),
        (-9.241, 2.0, 1.6968),
        (-35.6, d8, None),
        (0.0, 0.0, None),
        (-14.319, 2.2, 1.5533),  # 10
        (-9.932, 0.4, None),
        (10.62, 2.2, 1.804),
        (-32.86, 2.3, None),
        (9.588, 0.7, 1.9229),
        (3.902, 1.26, 1.5952),  # 15
        (7.69, 0.16, None),
        (6.691, 2.81, 1.497),
        (-8.779, 0.27, None),
        (53.378, 1.14, 1.5533),
        (331.544, d20, None),  # 20
        (0.0, 1.4, 1.5163),
        (0.0, 0.5, None),  # 22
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
lens = build(table, epd=epd, angle=88.7)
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
