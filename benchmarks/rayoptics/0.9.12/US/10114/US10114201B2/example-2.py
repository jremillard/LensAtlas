"""US10114201B2/example-2: zoom lens, 12 elements, 4.197 to 23.904 mm, f/1.65 to 3.43. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d9, d18, d20, d22
    1: (4.1966, 1.64659, 62.1204, 34.1496, 1.6271, 2.49, 5.403567),
    2: (10.2824, 2.36958, None, 9.8044, 6.0477, 5.9849, 5.403473),
    3: (23.9042, 3.42633, None, 0.4, 12.7331, 14.3676, 5.403684),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.0112535, -3.93251e-05, 5.25752e-08, -2.13464e-09, 1.69349e-11, -6.89571e-14),
    10: (0.0, -5.02119e-05, -5.25951e-07, 1.4617e-08, -2.12088e-10, 0.0),
    11: (0.0, 6.50935e-05, -6.56459e-07, 1.72763e-08, -2.31591e-10, 0.0),
    19: (0.0, -8.51221e-04, 5.4829e-05, -2.04718e-06, 3.39677e-08, 0.0),
    20: (0.0, -9.97137e-04, 6.46414e-05, -2.81691e-06, 4.92889e-08, 1.85e-10),
    21: (0.0, 1.03098e-04, -1.27352e-06, 1.52294e-07, -2.05158e-09, 0.0),
    22: (0.0, 1.86735e-04, -3.27827e-06, 2.46611e-07, -3.42263e-09, 0.0),
}  # fmt: skip


def rows(d9, d18, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (44.2231, 1.4, (1.7725, 49.6)),  # 1
        (12.9078, 7.0761, None),
        (-168.801, 1.0, (1.80755, 40.9)),
        (16.376, 1.1703, None),
        (29.0282, 0.85, (1.48749, 70.4)),  # 5
        (17.5367, 4.2916, (1.92286, 20.9)),
        (1850.9574, 2.3365, None),
        (-20.6826, 0.75, (1.7725, 49.6)),
        (-56.759, d9, None),
        (15.7926, 4.4562, (1.55352, 71.4)),  # 10
        (-36.0997, 1.6402, None),
        (0.0, 1.5577, None),  # 12: stop
        (46.9546, 0.7, (1.834, 37.3)),
        (13.5148, 5.8445, (1.497, 81.6)),
        (-15.7205, 0.2, None),  # 15
        (18.5903, 3.7624, (1.59282, 68.6)),
        (-21.5776, 0.6, (1.834, 37.3)),
        (84.9791, d18, None),
        (58.5672, 0.7, (1.684, 31.3)),
        (7.586, d20, None),  # 20
        (22.186, 3.5427, (1.81607, 24.1)),
        (-27.994, d22, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
