"""US9500842B2/example-1: zoom lens, 17 elements, 12.4 to 19.88 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d12, d13, d20, d27, d35
    1: (12.4, 4.1, 60.18, 26.7, 4.02, 1.0, 4.59, 38.8),
    2: (17.15, 4.1, 51.59, 11.08, 2.15, 2.87, 2.29, 45.68),
    3: (23.6, 4.1, 42.51, 0.5, 0.5, 4.52, 0.5, 55.61),
    4: (14.89, 4.1, 55.46, 16.71, 3.33, 1.69, 3.08, 42.6),
    5: (19.88, 4.1, 47.42, 5.68, 1.42, 3.6, 1.31, 49.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 8.61533e-06, -8.52847e-09, 1.71522e-11, -1.87989e-14, 1.4282e-17),
    6: (-0.941745, 2.13551e-05, -5.61566e-08, 4.23721e-11, -2.55585e-13, 1.76981e-16),
    35: (-16.5308, 1.81854e-05, 1.25373e-07, 5.64157e-10, -1.78189e-12, 1.99683e-14),
}  # fmt: skip


def rows(d12, d13, d20, d27, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (38.185, 3.1, (2.001, 29.1)),  # 1
        (25.262, 9.54, None),
        (36.27, 2.5, (1.883, 40.8)),
        (22.105, 6.42, None),
        (29.521, 2.3, (1.55332, 71.7)),  # 5
        (17.529, 7.46, None),
        (72.683, 1.62, (1.91082, 35.3)),
        (33.654, 7.42, None),
        (-52.842, 1.6, (1.497, 81.5)),
        (68.106, 2.02, None),  # 10
        (46.7, 5.8, (1.72047, 34.7)),
        (-94.149, d12, None),
        (0.0, d13, None),
        (27.216, 1.2, (1.88202, 37.2)),
        (14.509, 3.53, (1.62004, 36.3)),  # 15
        (-509.663, 1.0, None),
        (-29.731, 3.38, (1.92286, 18.9)),
        (-31.669, 3.74, None),
        (68.147, 1.93, (1.43875, 94.9)),
        (-83.666, d20, None),  # 20
        (0.0, 5.3, None),  # 21: stop
        (-58.487, 1.25, (2.00272, 19.3)),
        (2078.095, 0.54, None),
        (-71.463, 1.0, (1.7725, 49.6)),
        (30.889, 2.24, (1.80809, 22.8)),  # 25
        (-122.485, 1.0, None),
        (0.0, d27, None),
        (18.59, 4.59, (1.497, 81.5)),
        (-31.917, 0.1, None),
        (-800.695, 1.0, (2.0033, 28.3)),  # 30
        (24.033, 0.0, None),
        (24.033, 5.37, (1.43875, 94.9)),
        (-48.503, 0.0, None),
        (-48.503, 1.4, (1.85135, 40.1)),
        (-54.144, d35, None),  # 35
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
