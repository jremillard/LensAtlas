"""US12572001B2/embodiment-2: zoom lens, 13 elements, 15.45 to 29.15 mm, f/4.6 to 6.36. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d8, d19, d21, d23
    1: (15.45, 4.6, 49.88, 24.84, 2.86, 9.0, 1.2),
    2: (20.53, 5.27, 45.31, 12.64, 4.14, 7.72, 7.19),
    3: (29.15, 6.36, 36.58, 1.2, 6.51, 5.35, 16.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, -3.17244e-05, 2.39294e-07, -2.65521e-09, 1.39956e-11),
    23: (0.0, -7.7828e-06, 1.77889e-07, -9.23774e-10, 4.78158e-12),
}  # fmt: skip


def rows(d8, d19, d21, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (39.485, 1.8, (2.001, 29.1)),  # 1
        (19.277, 6.35, None),
        (81.393, 1.4, (1.90043, 37.4)),
        (21.695, 6.53, None),
        (-37.674, 1.3, (1.497, 81.5)),  # 5
        (45.445, 1.55, None),
        (48.066, 6.33, (1.8061, 33.3)),
        (-58.121, d8, None),
        (75.709, 2.91, (1.6393, 44.9)),
        (-99.071, 5.0, None),  # 10
        (0.0, 3.0, None),  # 11: stop
        (90.807, 1.0, (1.804, 46.5)),
        (21.203, 2.41, (1.713, 53.9)),
        (-125.965, 2.0, None),
        (14.434, 3.39, (1.48749, 70.2)),  # 15
        (47.619, 3.38, None),
        (40.616, 1.0, (1.90043, 37.4)),
        (10.473, 5.52, (1.497, 81.5)),
        (-36.785, d19, None),
        (-24.105, 1.1, (1.801, 35)),  # 20
        (-332.736, d21, None),
        (-50.0, 3.0, (1.5311, 55.9)),
        (-33.834, d23, None),
        (-186.603, 4.91, (1.804, 46.5)),
        (-45.0, 13.5, None),  # 25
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
