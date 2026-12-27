"""US10502937B2/example-6: zoom lens, 14 elements, 3.78 to 54.613 mm, f/1.63 to 3.75. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d19, d21, d28
    1: (3.78, 1.632, 48.0, 0.603, 36.926, 24.308, 1.799, 10.109, 3.499527),
    2: (13.74, 2.5, None, 21.848, 15.681, 10.064, 6.269, 19.883, 3.500333),
    3: (54.613, 3.75, None, 36.537, 0.992, 1.292, 22.454, 12.47, 3.502493),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 1.7269e-04, -4.9963e-06, 5.4713e-08, -2.7019e-10, 2.7246e-13),
    9: (0.0, 4.4452e-05, -4.9766e-06, 5.7002e-08, -2.6888e-10, 1.5129e-13),
    15: (0.0, -1.6223e-05, 8.2504e-08, -5.5426e-10, 7.4366e-12, 0.0),
    16: (0.0, 1.873e-05, 9.2568e-08, -3.3102e-10, 5.4108e-12, 0.0),
    20: (0.0, 6.7698e-05, -3.6946e-06, 6.8717e-08, -1.1558e-10, 0.0),
    21: (0.0, 1.6916e-05, -4.2381e-06, 2.7232e-08, 1.0014e-09, 0.0),
    22: (0.0, -1.4544e-06, 8.5123e-07, -4.1792e-08, 4.5516e-10, 0.0),
    23: (0.0, 3.6019e-04, -2.3466e-06, -1.3355e-08, 4.7183e-10, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d19, d21, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (160.145, 1.4, (1.8, 29.84)),  # 1
        (32.5, 9.17, (1.497, 81.54)),
        (847.88, 0.15, None),
        (41.118, 5.42, (1.883, 40.76)),
        (324.195, d5, None),  # 5
        (307.32, 0.8, (1.755, 52.32)),
        (10.35, 6.112, None),
        (-54.466, 0.7, (1.8208, 42.71)),
        (16.731, 2.792, None),
        (-35.832, 1.504, (2.001, 29.13)),  # 10
        (-86.581, 0.15, None),
        (74.375, 2.8, (2.00069, 25.46)),
        (-34.468, d13, None),
        (0.0, d14, None),  # 14: stop
        (15.689, 3.7, (1.8061, 40.88)),  # 15
        (-823.175, 2.682, None),
        (27.87, 0.549, (2.0033, 28.27)),
        (9.161, 6.213, (1.59282, 68.63)),
        (-52.888, d19, None),
        (-60.286, 0.55, (1.497, 81.54)),  # 20
        (10.8, d21, None),
        (10.697, 5.7, (1.497, 81.54)),
        (-25.946, 1.0, None),
        (207.06, 0.5, (2.001, 29.13)),
        (8.7, 5.3, (1.741, 52.64)),  # 25
        (-19.281, 1.0, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, d28, None),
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
