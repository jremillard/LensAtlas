"""Zoom lens, 12 elements, 7.2 to 13.6 mm, f/3.55 to 4.55. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d2, d9, d11, d21
    1: (2.02817, 2.002, 14.725, 5.585, 8.95),
    2: (2.38961, 6.557, 8.893, 4.566, 11.247),
    3: (2.98901, 9.751, 1.6, 3.468, 16.443),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-2.1413, 0.000264855, -1.3881e-06, 1.32889e-08, -6.76083e-11),
    6: (-5.2267, 0.000273709, -1.40274e-06, 1.65481e-08, -4.59585e-11),
    21: (-0.2452, 0.000141639, 1.03122e-06, -6.77508e-09, 2.70786e-10),
}  # fmt: skip


def rows(d2, d9, d11, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (44.7198, 7.4084, 1.5168),  # 1
        (85.2163, d2, None),
        (40.9646, 1.6, 1.69412),
        (9.2893, 8.51, None),
        (-185.386, 1.0, 1.77387),  # 5
        (13.9269, 4.1, None),
        (59.8385, 1.0, 1.49782),
        (14.0189, 3.55, 1.834),
        (123.5879, d9, None),
        (79.9753, 1.35, 1.58144),  # 10
        (-39.3744, d11, None),
        (0.0, 0.8, None),
        (13.2562, 2.0, 1.49782),
        (-15.04, 0.8, 1.744),
        (26.7221, 1.33, None),  # 15
        (13.3337, 0.8, 1.85026),
        (10.0972, 3.15, 1.5168),
        (-24.7694, 4.44, None),
        (53.6117, 4.0, 1.49782),
        (-10.0893, 1.0, 1.77387),  # 20
        (-46.0788, d21, None),
        (0.0, 2.79, 1.5168),
        (0.0, 2.162, None),  # 23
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
lens = build(table, epd=epd, angle=48.435)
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
