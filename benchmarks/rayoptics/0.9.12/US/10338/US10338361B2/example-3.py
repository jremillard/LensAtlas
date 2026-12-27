"""US10338361B2/example-3: zoom lens, 14 elements, 8.293 to 17.287 mm, f/2.91 to 4. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d8, d17, d20, d25
    1: (8.2926, 2.91114, 53.4394, 27.1193, 1.0, 2.0072, 16.518788),
    2: (11.4941, 3.66667, None, 13.5206, 1.3035, 2.4916, 19.838203),
    3: (17.2867, 3.99781, None, 0.962, 3.4953, 2.0, 24.713286),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.09991, 4.72872e-05, -9.32205e-07, 7.99627e-09, -3.01266e-11, 4.27081e-14),
    4: (-0.587632, 3.18731e-05, -2.19619e-06, 1.92127e-08, -7.25028e-11, -3.66905e-25),
    9: (9.55981, -8.28244e-05, 6.86734e-07, -1.19701e-08, 2.3327e-10, 1.17058e-30),
    10: (0.468714, -1.61378e-05, 3.87331e-07, -3.60392e-09, 8.92024e-11, 1.50418e-27),
    21: (1.73261, 2.05696e-05, -2.28506e-07, 4.59923e-09, -2.7725e-11, -2.77381e-24),
    22: (-0.147623, 8.00543e-05, -6.07163e-07, 6.05844e-09, -3.82506e-11, -3.53748e-26),
}  # fmt: skip


def rows(d8, d17, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.1405, 2.0, (1.83481, 42.7)),  # 1
        (19.8714, 3.0958, None),
        (14.2426, 2.0, (1.7834, 48.4)),
        (8.5809, 12.3075, None),
        (-55.0977, 3.3996, (1.53992, 65.4)),  # 5
        (23.2721, 0.6004, None),
        (23.2721, 3.6494, (1.78134, 26.5)),
        (169.4645, d8, None),
        (-34.4761, 3.8393, (1.58575, 59.5)),
        (-16.4472, 0.3, None),  # 10
        (0.0, 7.3924, None),  # 11: stop
        (-169.348, 2.737, (1.84664, 25.5)),
        (-10.2006, 0.5, (2.001, 29.1)),
        (14.785, 3.4391, (1.65672, 56.7)),
        (-22.8549, 0.3, None),  # 15
        (31.7977, 7.9906, (1.497, 81.6)),
        (-15.2426, d17, None),
        (76.7862, 3.06, (1.94595, 18)),
        (-20.5831, 0.7, (1.8457, 32.5)),
        (34.4568, d20, None),  # 20
        (29.3128, 3.6845, (1.487, 70.4)),
        (-17.8685, 1.0, None),
        (-18.848, 0.7, (1.83338, 29.4)),
        (11.4198, 3.4872, (1.57884, 62.7)),
        (-175.0902, d25, None),  # 25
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
