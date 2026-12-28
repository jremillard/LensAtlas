"""US8416508B2/table-6: zoom lens, 6 elements, 3.7 to 10.5 mm, f/3.5 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d13, d15, d19
    1: (3.7, 3.5, 41.6, 7.733, 2.0, 3.036, 0.000425),
    2: (6.2, 4.7, 26.8, 3.917, 5.428, 3.425, -0.000449),
    3: (10.5, 6.0, 15.5, 0.399, 1.491, 10.88, 0.000488),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 5.741e-04, 1.283e-04, 6.7e-07),
    6: (0.0, -9.27e-03, 1.614e-03, -7.9e-05),
    7: (0.0, -9.48e-03, 1.117e-03, -6.94e-05),
    8: (0.0, -9.5e-04, -5.14e-05, 0.0),
    10: (0.0, -2.507e-03, -1.94e-04, -1.063e-04),
    11: (0.0, 6.909e-03, -1.657e-03, 8.58e-05),
    12: (0.0, 1.667e-03, -2.288e-03, 3.98e-04),
    13: (0.0, 8.5e-05, -4.785e-04, 3.152e-04),
    14: (0.0, -1.305e-03, -3.332e-04, 5.71e-06),
    15: (0.0, -1.46e-03, -2.502e-04, -3e-06),
}  # fmt: skip


def rows(d8, d13, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.5, (1.7725, 49.6)),  # 1
        (5.41, 0.75, None),
        (0.0, 4.27, (1.744, 44.9)),
        (0.0, 0.1, None),
        (-120.0, 0.5, (1.54358, 55.7)),  # 5
        (4.1, 0.18, None),
        (3.94, 1.15, (1.60641, 27.2)),
        (17.72, d8, None),
        (0.0, 0.0, None),  # 9: stop
        (3.62, 2.1, (1.4971, 81.6)),  # 10
        (-4.6, 0.67, None),
        (-120.0, 0.6, (1.60641, 27.2)),
        (4.16, d13, None),
        (-240.0, 1.0, (1.54358, 55.7)),
        (-12.28, d15, None),  # 15
        (0.0, 3.6, (1.744, 44.9)),
        (0.0, 0.2, None),
        (0.0, 0.445, (1.5168, 64.2)),
        (0.0, d19, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
