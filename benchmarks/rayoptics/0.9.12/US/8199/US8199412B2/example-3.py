"""US8199412B2/example-3: zoom lens, 11 elements, 5.12 to 24.43 mm, f/4 to 5.99. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d12, d13, d21, d23
    1: (5.12, 4.0, 37.7, 1.07, 7.86, 9.37, 2.41, 3.1),
    2: (6.96, 4.61, None, 2.64, 6.29, 7.86, 4.13, 2.89),
    3: (10.69, 5.42, None, 5.06, 3.88, 6.08, 5.64, 3.16),
    4: (16.96, 4.74, None, 7.06, 1.85, 3.66, 8.15, 3.07),
    5: (24.43, 5.99, None, 8.14, 0.8, 0.79, 10.44, 3.65),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -5.64757e-06, -1.75719e-07, -2.58535e-08, -2.99503e-11),
    6: (0.126, 1.5151e-04, -5.39429e-07, -6.26351e-09, -1.88376e-10),
    8: (0.0, 2.5796e-06, -8.09928e-06, 1.39945e-06, -3.72977e-08),
    9: (0.0, -3.16909e-04, 4.4057e-06, 2.29187e-07, 1.93619e-08),
    14: (0.0, -4.65776e-04, 2.60559e-06, -7.26532e-08, 4.5849e-11),
    15: (0.0, 1.8796e-04, 2.69455e-06, -6.05279e-10, 0.0),
    22: (0.0, 8.34878e-05, 1.55562e-05, -3.05938e-06, 1.1836e-07),
    23: (0.0, 1.73085e-04, -3.84884e-06, -2.40611e-06, 1.12921e-07),
}  # fmt: skip


def rows(d7, d12, d13, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.412, 0.7, (2.00069, 25.46)),  # 1
        (10.211, 2.62, None),
        (0.0, 8.15, (1.84666, 23.78)),
        (0.0, 0.2, None),
        (18.525, 2.75, (1.6935, 53.21)),  # 5
        (-12.193, -0.5, None),
        (0.0, d7, None),
        (-10.918, 0.7, (1.8061, 40.92)),
        (26.906, 0.61, None),
        (-46.388, 1.72, (1.92286, 20.88)),  # 10
        (-9.328, 0.47, (1.816, 46.62)),
        (300.524, d12, None),
        (0.0, d13, None),  # 13: stop
        (7.032, 2.77, (1.497, 81.54)),
        (-14.045, 0.2, None),  # 15
        (13.624, 3.59, (1.497, 81.54)),
        (-7.326, 0.5, (1.744, 44.78)),
        (-23.826, 0.59, None),
        (15.833, 0.5, (1.90366, 31.32)),
        (4.082, 1.97, (1.48749, 70.23)),  # 20
        (4.954, d21, None),
        (15.665, 1.9, (1.53071, 55.6)),
        (-42.652, d23, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),  # 25
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),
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
