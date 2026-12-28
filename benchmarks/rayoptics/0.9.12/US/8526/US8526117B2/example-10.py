"""US8526117B2/example-10: zoom lens, 14 elements, 5.01 to 100.05 mm, f/1.85 to 3.5. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d20, d23, d26
    1: (5.01, 1.85, 34.72, 1.11, 31.34, 29.66, 3.55, 4.2, 7.3),
    2: (28.03, 3.07, 7.06, 22.49, 9.96, 15.55, 17.66, 4.76, 1.92),
    3: (100.05, 3.5, 1.99, 30.0, 2.45, 2.5, 30.71, 7.19, 3.4),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0648279, -1.28952e-05, 6.60944e-09, -7.46413e-11),
    16: (0.0, 2.32717e-05, 2.26643e-08, 0.0),
    23: (0.0, 4.65118e-05, 3.72789e-08, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d23, d26):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (81.746, 1.3, (1.99449, 25.9)),  # 1
        (39.938, 6.88, (1.72201, 54.9)),
        (666.31, 0.15, None),
        (37.594, 5.7, (1.72849, 54.7)),
        (122.752, d5, None),  # 5
        (109.949, 0.9, (1.81209, 40.2)),
        (11.262, 4.13, None),
        (-571.7, 4.0, (1.68226, 56.4)),
        (32.224, 3.01, None),
        (-20.124, 0.43, (1.70971, 55.4)),  # 10
        (130.05, 0.15, None),
        (46.0, 2.43, (1.94595, 18)),
        (-66.407, d13, None),
        (0.0, d14, None),  # 14: stop
        (16.616, 4.13, (1.48749, 70.4)),  # 15
        (-81.195, 8.36, None),
        (20.867, 0.8, (1.82118, 24.8)),
        (11.026, 1.0, None),
        (12.283, 5.51, (1.48749, 70.4)),
        (-58.839, d20, None),  # 20
        (-58.485, 0.87, (1.84666, 23.8)),
        (-31.732, 1.0, (1.58313, 59.4)),
        (13.983, d23, None),
        (18.347, 4.31, (1.6968, 55.5)),
        (-12.215, 0.8, (1.84666, 23.8)),  # 25
        (-21.949, d26, None),
        (0.0, 1.94, (1.51633, 64.1)),
        (0.0, 1.99, None),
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
