"""US9500842B2/example-2: zoom lens, 18 elements, 11.4 to 20.47 mm, f/4.1. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d12, d13, d20, d28, d36
    1: (11.4, 4.1, 62.21, 24.72, 5.35, 1.0, 7.05, 38.8),
    2: (17.21, 4.1, 51.51, 8.49, 2.42, 3.93, 2.95, 47.16),
    3: (23.6, 4.1, 42.51, 0.5, 0.5, 5.85, 0.5, 57.21),
    4: (14.4, 4.1, 56.36, 13.91, 4.08, 2.27, 4.69, 43.3),
    5: (20.47, 4.1, 46.59, 3.93, 1.4, 4.94, 0.96, 52.13),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 7.43934e-06, -3.80475e-09, 1.6287e-11, -2.54166e-14, 2.55155e-17),
    6: (-1.06541, 1.7164e-05, -4.20554e-08, 3.51755e-11, -2.27683e-13, 1.99376e-16),
    14: (-0.656414, -1.81728e-07, -7.3792e-08, 2.05476e-09, -2.78714e-11, 1.33883e-13),
    36: (-15.7779, 1.87397e-05, 1.56074e-07, 8.22872e-10, -4.88798e-12, 4.50788e-14),
}  # fmt: skip


def rows(d12, d13, d20, d28, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (39.531, 3.1, (2.001, 29.1)),  # 1
        (26.215, 9.73, None),
        (36.904, 2.5, (1.883, 40.8)),
        (22.374, 8.25, None),
        (29.106, 2.3, (1.55332, 71.7)),  # 5
        (19.423, 6.71, None),
        (71.914, 1.62, (1.91082, 35.3)),
        (33.432, 7.99, None),
        (-56.532, 1.6, (1.497, 81.5)),
        (48.416, 2.89, None),  # 10
        (43.062, 5.43, (1.72047, 34.7)),
        (-164.562, d12, None),
        (0.0, d13, None),
        (28.452, 1.2, (1.88202, 37.2)),
        (17.272, 3.08, (1.62004, 36.3)),  # 15
        (412.769, 1.1, None),
        (-32.489, 2.0, (1.92286, 18.9)),
        (-31.649, 3.34, None),
        (56.306, 1.94, (1.43875, 94.9)),
        (-110.152, d20, None),  # 20
        (0.0, 2.37, None),  # 21: stop
        (-71.556, 1.25, (2.001, 29.1)),
        (239.288, 0.53, None),
        (-75.928, 1.0, (1.7725, 49.6)),
        (79.219, 1.55, (1.92286, 18.9)),  # 25
        (-199.961, 1.51, (1.72151, 29.2)),
        (-188.016, 1.0, None),
        (0.0, d28, None),
        (18.213, 4.95, (1.497, 81.5)),
        (-30.733, 0.1, None),  # 30
        (416.278, 1.0, (2.0033, 28.3)),
        (22.659, 0.0, None),
        (22.659, 4.48, (1.43875, 94.9)),
        (-33.949, 0.0, None),
        (-33.949, 1.4, (1.85135, 40.1)),  # 35
        (-50.079, d36, None),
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
