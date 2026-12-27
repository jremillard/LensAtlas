"""US11269165B2/example-5: zoom lens, 12 elements, 15.45 to 67.9 mm, f/3.93 to 7.31. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d2, d8, d14, d17, d19, d21, d23
    1: (15.45, 3.93, 42.4, 0.44, 14.34, 3.19, 2.5, 4.98, 0.8, 12.4),
    2: (37.46, 5.64, None, 13.26, 4.04, 1.31, 1.86, 7.5, 5.11, 22.39),
    3: (67.9, 7.31, None, 23.04, 0.8, 1.14, 1.39, 8.14, 21.73, 24.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (0.0, 1.15592e-04, -1.12329e-06, 7.29338e-08, -3.97268e-09, 5.47289e-11),
    20: (0.0, 5.14039e-05, -2.27979e-06, 6.14878e-08, -1.24789e-09, 1.03195e-11),
    21: (0.0, 1.46631e-05, -1.60734e-06, 3.2865e-08, -5.34487e-10, 3.62883e-12),
}  # fmt: skip


def rows(d2, d8, d14, d17, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.906, 4.05, (1.59282, 68.6)),  # 1
        (178.294, d2, None),
        (68.64, 0.8, (2.0509, 26.9)),
        (11.645, 5.22, None),
        (-30.797, 0.7, (1.497, 81.5)),  # 5
        (19.833, 0.79, None),
        (19.686, 2.89, (1.92286, 20.9)),
        (143.641, d8, None),
        (23.677, 1.61, (2.0509, 26.9)),
        (-230.793, 1.89, None),  # 10
        (19.523, 2.47, (1.618, 63.3)),
        (-19.345, 0.5, (2.00069, 25.5)),
        (25.424, 2.23, None),
        (0.0, d14, None),  # 14: stop
        (15.087, 0.5, (1.83481, 42.7)),  # 15
        (7.584, 4.64, (1.61881, 63.9)),
        (-16.097, d17, None),
        (-110.079, 0.5, (1.6134, 44.3)),
        (14.834, d19, None),
        (-54.976, 1.5, (1.5311, 55.9)),  # 20
        (-2568.724, d21, None),
        (45.139, 2.32, (1.963, 24.1)),
        (176.222, d23, None),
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
