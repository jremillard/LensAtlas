"""US9453993B2/example-4: zoom lens, 18 elements, 10.3 to 145.5 mm, f/4.12 to 5.77. RayOptics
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
STOP = 13  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d12, d13, d16, d27, d30
    1: (10.30004, 4.12, 39.65487, 2.1, 22.2385, 3.91359, 3.65694, 1.26857, 14.049344),
    2: (17.99586, 4.94, None, 12.12447, 16.6322, 2.69844, 4.8721, 9.13237, 14.048946),
    3: (60.49785, 5.67, None, 32.02336, 7.10168, 3.5886, 3.98194, 25.54504, 14.047475),
    4: (100.4928, 5.75, None, 38.52508, 3.992, 3.47054, 4.1, 27.42933, 14.048613),
    5: (145.50011, 5.77, None, 41.21393, 2.2, 1.8, 5.77054, 32.19314, 14.048159),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-10.0, 1.14894e-05, 2.79933e-07, -1.11589e-08, 1.42629e-10, -6.4493e-13),
    23: (0.0, -3.10495e-05, 4.64001e-07, -2.52074e-09, 1.73753e-10, 0.0),
    27: (0.0, -5.63578e-05, -8.97938e-08, 1.47935e-09, -1.36135e-11, 0.0),
    30: (0.0, 2.81743e-05, -2.96842e-08, -7.80468e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d13, d16, d27, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (128.2103, 1.635, (1.95, 29.37)),  # 1
        (42.8046, 8.6432, (1.49782, 82.57)),
        (-200.0, 0.1, None),
        (42.6819, 4.9663, (1.816, 46.59)),
        (290.0414, d5, None),  # 5
        (500.0, 1.0, (1.85135, 40.1)),
        (9.6706, 3.8612, None),
        (-31.634, 1.0, (1.883, 40.66)),
        (50.5774, 0.386, None),
        (20.2802, 4.0969, (1.80809, 22.74)),  # 10
        (-12.7389, 1.0, (1.90265, 35.73)),
        (182.6358, d12, None),
        (0.0, d13, None),  # 13: stop
        (22.0943, 1.0, (1.883, 40.66)),
        (12.0211, 3.4295, (1.59319, 67.9)),  # 15
        (-54.4618, d16, None),
        (13.5315, 7.0129, (1.816, 46.59)),
        (20.2242, 1.0, (1.85026, 32.35)),
        (10.9126, 2.0, None),
        (18.6799, 3.1628, (1.5168, 63.88)),  # 20
        (-12.1205, 1.0, (1.85026, 32.35)),
        (-21.9214, 1.5, None),
        (-2373.204, 1.0, (1.8061, 40.71)),
        (15.4976, 2.3426, None),
        (18.1342, 5.9256, (1.56732, 42.58)),  # 25
        (-8.0, 1.0, (1.85135, 40.1)),
        (-22.6238, d27, None),
        (-75.6072, 2.0606, (1.49782, 82.57)),
        (-18.0744, 1.0, (1.83441, 37.28)),
        (-25.811, d30, None),  # 30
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
