"""US10234663B2/example-4: zoom lens, 18 elements, 10.3 to 145.498 mm, f/4.12 to 5.85. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d13, d16, d27, d30
    1: (10.3, 4.12, 39.49758, 2.1, 22.31334, 3.17825, 3.8222, 1.23135, 13.949354),
    2: (59.49985, 5.76, None, 32.37072, 6.07934, 4.10045, 2.9, 12.66515, 25.450764),
    3: (145.49848, 5.85, None, 41.89456, 2.2, 1.8, 5.20045, 16.54997, 28.948731),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (10.0, 2.16452e-05, -6.30268e-08, -2.73814e-09, 5.05766e-11, -2.6189e-13),
    23: (0.0, -2.28843e-05, 8.75761e-07, -2.20702e-08, 4.21746e-10, 0.0),
    27: (0.0, -8.32547e-05, -6.55824e-08, 1.23463e-09, -5.63694e-11, 0.0),
    30: (0.0, 3.80084e-05, -2.56034e-08, 4.99788e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d13, d16, d27, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (128.6583, 1.635, (1.95, 29.37)),  # 1
        (43.3153, 8.5924, (1.49782, 82.57)),
        (-200.5952, 0.1, None),
        (41.6932, 4.9416, (1.816, 46.59)),
        (226.2028, d5, None),  # 5
        (500.0, 1.0, (1.851348, 40.1)),
        (9.4698, 3.7102, None),
        (-51.4849, 1.0, (1.883, 40.66)),
        (32.3052, 0.4591, None),
        (17.6836, 4.3937, (1.80809, 22.74)),  # 10
        (-11.5727, 1.0, (1.90265, 35.72)),
        (68.1728, d12, None),
        (0.0, d13, None),  # 13: stop
        (23.9084, 1.0, (1.883, 40.66)),
        (12.054, 3.5286, (1.59319, 67.9)),  # 15
        (-41.2723, d16, None),
        (13.3372, 7.1262, (1.816, 46.59)),
        (23.6925, 1.0, (1.85026, 32.35)),
        (10.6208, 2.0, None),
        (22.6183, 3.2312, (1.5168, 63.88)),  # 20
        (-10.6478, 1.0, (1.85026, 32.35)),
        (-17.8847, 1.5, None),
        (88.9298, 1.0, (1.8061, 40.73)),
        (14.7135, 3.267, None),
        (17.6589, 5.9445, (1.56732, 42.58)),  # 25
        (-8.0, 1.0, (1.851348, 40.1)),
        (-23.1716, d27, None),
        (-86.3077, 1.3257, (1.49782, 82.57)),
        (-40.437, 1.0, (1.83441, 37.28)),
        (-70.0, d30, None),  # 30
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
