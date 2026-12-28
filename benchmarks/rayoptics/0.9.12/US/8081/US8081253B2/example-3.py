"""US8081253B2/example-3: zoom lens, 6 elements, 4.07 to 14.25 mm, f/2.96 to 6.17. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d9, d13
    1: (4.07, 2.96, 43.91, 11.65, 2.3, 2.74),
    2: (6.43, 3.68, None, 6.36, 4.83, 2.85),
    3: (14.25, 6.17, None, 1.6, 13.74, 2.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.4862e-03, -3.26084e-05, -1.55682e-07, 7.46342e-09, 0.0, 0.0),
    2: (0.392, 1.5571e-03, 1.17426e-05, -2.92295e-07, -1.27276e-07, 0.0, 0.0),
    3: (0.0, 2.81277e-04, 2.02191e-07, 0.0, 2.1004e-08, 2.0141e-09, -1.39554e-10),
    6: (-2.195, 1.00603e-03, -1.08685e-04, 1.06757e-06, -1.49012e-06, 0.0, 0.0),
    7: (0.0, 1.64463e-04, -4.05406e-05, -1.34042e-05, 0.0, 0.0, 0.0),
    13: (-1.481, 1.97334e-04, -1.36749e-05, 1.20016e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-57.999, 0.8, (1.85135, 40.1)),  # 1
        (6.2, 2.5, None),
        (11.815, 1.19, (2.10225, 16.8)),
        (18.266, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (4.296, 2.27, (1.54969, 71.75)),
        (-9.05, 0.1, None),
        (5.495, 1.35, (1.92286, 20.88)),
        (2.856, d9, None),
        (-10.0, 0.8, (1.52542, 55.78)),  # 10
        (-11.124, 0.16, None),
        (-15.0, 1.68, (1.58313, 59.38)),
        (-5.592, d13, None),
        (0.0, 0.5, (1.54771, 62.84)),
        (0.0, 0.5, None),  # 15
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
