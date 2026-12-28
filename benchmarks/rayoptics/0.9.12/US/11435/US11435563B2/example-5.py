"""US11435563B2/example-5: zoom lens, 20 elements, 24.72 to 67.9 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d21, d28, d31, d33, d35
    1: (24.72, 2.91, 41.19, 0.8, 27.84, 7.7, 2.45, 13.79, 0.8, 10.83),
    2: (44.0, 2.91, 26.18, 16.33, 14.26, 3.34, 1.6, 17.76, 2.55, 15.81),
    3: (67.9, 2.91, 17.67, 26.39, 5.01, 1.65, 1.81, 18.44, 5.0, 20.79),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (0.0, -3.32723e-06, -8.11631e-09, 3.31457e-11, -2.01651e-13, 3.05887e-16),
    19: (0.0, 1.5166e-06, -6.1982e-09, 1.09651e-10, -7.26807e-13, 1.58997e-15),
    28: (0.0, 2.2753e-05, -2.75454e-10, 5.0867e-10, -3.58809e-12, 1.05766e-14),
    33: (0.0, -3.65611e-06, -7.97771e-09, -1.77502e-11, 8.82983e-14, -3.07075e-16),
}  # fmt: skip


def rows(d5, d12, d21, d28, d31, d33, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (200.0, 2.1, (1.80809, 22.8)),  # 1
        (92.909, 5.94, (1.7725, 49.6)),
        (369.7, 0.15, None),
        (58.021, 7.51, (1.72916, 54.7)),
        (167.674, d5, None),  # 5
        (206.797, 1.35, (1.883, 40.8)),
        (18.816, 9.65, None),
        (-106.15, 1.3, (1.53775, 74.7)),
        (25.609, 6.02, (1.85478, 24.8)),
        (70.006, 2.45, None),  # 10
        (-221.64, 2.95, (1.854, 40.4)),
        (-99.731, d12, None),
        (0.0, 0.4, None),  # 13: stop
        (49.441, 3.72, (1.883, 40.8)),
        (163.827, 0.15, None),  # 15
        (37.488, 8.23, (1.497, 81.5)),
        (-30.9, 1.4, (1.95375, 32.3)),
        (-95.459, 1.02, None),
        (-155.61, 1.9, (1.76802, 49.2)),
        (65.0, 1.71, (1.90366, 31.3)),  # 20
        (123.887, d21, None),
        (28.654, 6.65, (1.497, 81.5)),
        (-77.933, 0.15, None),
        (72.759, 3.04, (1.59522, 67.7)),
        (-105.134, 0.15, None),  # 25
        (58.408, 5.3, (1.53775, 74.7)),
        (-29.821, 1.45, (1.854, 40.4)),
        (168.702, d28, None),
        (100.707, 1.9, (1.883, 40.8)),
        (-200.0, 0.9, (1.72493, 43.3)),  # 30
        (22.011, d31, None),
        (-30.0, 2.0, (1.58313, 59.4)),
        (-53.407, d33, None),
        (-1263.205, 3.58, (2.0509, 26.9)),
        (-69.134, d35, None),  # 35
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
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
