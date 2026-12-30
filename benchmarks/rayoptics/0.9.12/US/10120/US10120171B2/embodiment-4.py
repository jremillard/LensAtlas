"""Zoom lens, 10 elements, 1.15 to 1.86 mm, f/1.86. RayOptics 0.9.12.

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
    1: (0.61828, 9.87, 1.45),
    2: (0.806452, 4.62, 2.13),
    3: (1.0, 1.38, 2.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.91599e-05, 1.95889e-08, 2.35765e-13, -2.2989e-24),
    2: (0.0, -4.9507e-05, -1.03858e-07, 2.04512e-19, 0.0),
    10: (0.0, -0.000503695, -1.93973e-05, 9.23087e-06, 0.0),
    11: (0.0, 0.000113149, 4.22661e-05, -1.83881e-06, 0.0),
    19: (0.0, 0.000714424, 5.93826e-05, -2.20228e-06, 0.0),
    20: (0.0, 0.00223907, 0.000117517, 3.38135e-07, 5.34043e-18),
}  # fmt: skip


def rows(d8, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (42.218, 1.6, 1.6935),  # 1
        (11.925, 3.07, None),
        (23.944, 2.1, 1.713),
        (4.108, 3.82, None),
        (-9.872, 3.67, 1.9591),  # 5
        (-8.616, 0.24, None),
        (-7.977, 2.0, 1.757),
        (-31.722, d8, None),
        (0.0, 0.0, None),
        (-9.823, 2.19, 1.5533),  # 10
        (-6.287, 0.85, None),
        (8.955, 3.65, 1.804),
        (12.723, 1.56, None),
        (17.092, 1.8, 1.9229),
        (5.755, 1.71, 1.5952),  # 15
        (-22.728, 0.1, None),
        (6.69, 2.78, 1.497),
        (-11.749, 0.15, None),
        (20.188, 1.0, 1.5533),
        (99.863, d20, None),  # 20
        (0.0, 1.4, 1.5163),
        (0.0, 0.33, None),  # 22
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
lens = build(table, epd=epd, angle=87.8)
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
