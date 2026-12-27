"""US10018814B2/example-9: zoom lens, 16 elements, 16.48 to 58.22 mm, f/2.88 to 4.12. RayOptics
0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d18, d20, d28
    1: (16.48, 2.88, 40.8, 1.0, 18.736, 3.0, 2.622, 3.371),
    2: (34.64, 4.0, None, 13.429, 5.55, 4.0, 8.667, 13.123),
    3: (58.22, 4.12, None, 24.874, 0.8, 8.4, 16.304, 16.343),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.69588e-05, 3.57214e-07, -1.35769e-09, -1.2334e-11),
    7: (0.0, -6.31417e-05, 4.33769e-07, -2.98689e-09, 0.0),
    10: (0.0, -3.33886e-05, -8.50862e-09, 6.57751e-11, -1.1013e-12),
    16: (0.0, 3.56341e-05, 2.95618e-08, 4.30018e-10, -3.03421e-12),
    21: (0.0, -4.67403e-05, -4.2918e-07, 6.51605e-09, -3.8005e-11),
    22: (0.0, -5.25513e-05, -5.32941e-07, 1.01564e-08, -6.3678e-11),
    24: (0.0, -3.65458e-06, 5.64899e-08, -2.32781e-09, 1.69874e-11),
}  # fmt: skip


def rows(d3, d9, d18, d20, d28):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (49.45687, 1.5, (1.94594, 18)),  # 1
        (36.05142, 7.422, (1.804, 46.6)),
        (182.73858, d3, None),
        (62.21144, 1.0, (1.804, 46.6)),
        (11.36518, 9.019, None),  # 5
        (-34.02591, 1.0, (1.72903, 54)),
        (59.56235, 0.635, None),
        (53.3598, 2.208, (1.94594, 18)),
        (-520.59677, d9, None),
        (48.74985, 3.2, (1.72903, 54)),  # 10
        (-39.98129, 1.8, None),
        (0.0, 1.5, None),  # 12: stop
        (40.73217, 3.6, (1.48749, 70.3)),
        (55.90792, 1.0, (1.78472, 25.6)),
        (26.30167, 1.2, None),  # 15
        (53.91013, 2.184, (1.72903, 54)),
        (14.60197, 5.855, (1.49782, 82.6)),
        (-21.69065, d18, None),
        (42.13616, 1.825, (1.49782, 82.6)),
        (237.39522, d20, None),  # 20
        (47.1768, 2.761, (1.55332, 71.7)),
        (-706.5352, 1.5, None),
        (-100.28754, 1.0, (1.8208, 42.7)),
        (23.1855, 4.031, None),
        (31.73237, 3.065, (1.59319, 67.9)),  # 25
        (115.97342, 2.129, None),
        (33.27145, 4.2, (1.48749, 70.3)),
        (-144.40572, d28, None),
        (-26.64822, 0.9, (1.71736, 29.6)),
        (-33.43786, 13.038, None),  # 30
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
