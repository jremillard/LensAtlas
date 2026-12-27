"""US12052500B2/example-1: zoom lens, 21 elements, 24.72 to 67.66 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d24, d31, d33, d37
    1: (24.72, 2.91, 42.0, 0.8, 16.54, 11.55, 2.38, 12.58, 14.3),
    2: (43.76, 2.91, None, 17.81, 8.1, 5.41, 1.11, 13.85, 25.72),
    3: (67.66, 2.91, None, 28.91, 2.46, 3.56, 0.91, 14.04, 35.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (0.0, -5.69442e-06, -2.29053e-09, -4.72363e-11, 4.65343e-13, -1.99227e-15),
    22: (0.0, 1.87606e-06, 1.45872e-09, 2.78338e-11, -2.1098e-13, 3.9859e-16),
    30: (0.0, -2.01869e-05, 6.17344e-08, -2.64177e-10, -2.98832e-13, 2.64092e-15),
    31: (0.0, 1.63774e-06, 9.32838e-08, -2.34772e-10, -7.39973e-13, 4.51086e-15),
    34: (0.0, -2.51719e-05, 1.2518e-07, -5.32709e-10, 5.08044e-13, 7.3086e-16),
    35: (0.0, -2.60571e-05, 1.26402e-07, -6.23562e-10, 1.45147e-12, -1.3994e-15),
}  # fmt: skip


def rows(d5, d15, d24, d31, d33, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (211.125, 2.1, (1.8081, 22.8)),  # 1
        (80.66, 6.03, (1.7725, 49.6)),
        (248.854, 0.15, None),
        (57.558, 6.97, (1.7725, 49.6)),
        (160.44, d5, None),  # 5
        (66.217, 1.4, (1.883, 40.8)),
        (18.113, 8.41, None),
        (-206.71, 1.2, (1.618, 63.4)),
        (22.688, 4.36, (1.85478, 24.8)),
        (79.196, 4.2, None),  # 10
        (-35.317, 1.2, (1.58313, 59.4)),
        (-312.513, 0.43, None),
        (910.041, 5.47, (1.5927, 35.3)),
        (-19.928, 1.1, (1.883, 40.8)),
        (-47.138, d15, None),  # 15
        (0.0, 0.4, None),  # 16: stop
        (81.194, 4.45, (1.83481, 42.7)),
        (-54.244, 0.15, None),
        (41.217, 7.25, (1.497, 81.5)),
        (-32.257, 1.1, (2.00069, 25.5)),  # 20
        (-293.896, 2.41, None),
        (-71.464, 1.75, (1.76802, 49.2)),
        (64.99, 1.91, (1.8081, 22.8)),
        (199.742, d24, None),
        (30.855, 6.56, (1.59522, 67.7)),  # 25
        (-85.643, 0.35, None),
        (38.493, 1.2, (1.738, 32.3)),
        (22.868, 7.83, (1.53775, 74.7)),
        (-71.877, 0.15, None),
        (-4310.465, 1.7, (1.854, 40.4)),  # 30
        (109.508, d31, None),
        (53.194, 0.9, (1.804, 46.6)),
        (22.891, d33, None),
        (-42.821, 1.7, (1.58313, 59.4)),
        (-2156.781, 0.15, None),  # 35
        (344.261, 3.2, (2.001, 29.1)),
        (-88.67, d37, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
