"""US8264780B2/table-17: zoom lens, 9 elements, 3.31 to 31.78 mm, f/3.5 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d16, d18, d22
    1: (3.31, 3.5, 45.5, 0.4, 10.221, 2.2, 2.297, 0.59189),
    2: (14.2, 5.5, 11.2, 11.525, 2.885, 6.313, 4.35, 0.595421),
    3: (31.78, 6.0, 5.1, 16.475, 1.2, 13.617, 2.25, 0.601308),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 3.913e-04, -1.116e-05, 8.551e-08, 0.0),
    6: (0.0, -1.306e-03, -4.044e-05, 4.95e-07, 0.0),
    9: (0.0, -2.096e-03, -2.774e-04, 1.833e-05, -1.01e-07),
    10: (0.0, -1.623e-03, -1.998e-04, 1.145e-05, 0.0),
    12: (-1.0, -9.294e-04, 3.569e-05, 1.621e-05, 0.0),
    13: (0.0, 1.68e-03, 1.407e-05, 1.713e-05, 0.0),
    17: (0.0, -1.354e-04, -8.598e-05, -1.947e-05, 8.376e-07),
    18: (0.0, -2.629e-04, -7.381e-05, -2.114e-05, 9.619e-07),
}  # fmt: skip


def rows(d4, d10, d16, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (14.818, 0.75, (2.00272, 19.3)),  # 1
        (12.504, 0.42, None),
        (14.154, 2.756, (1.59282, 68.6)),
        (781.549, d4, None),
        (266.177, 0.6, (1.883, 40.8)),  # 5
        (3.784, 1.712, None),
        (43.818, 0.55, (1.755, 52.3)),
        (7.99, 0.15, None),
        (5.432, 1.041, (2.00178, 19.3)),
        (11.002, d10, None),  # 10
        (0.0, 0.6, None),  # 11: stop
        (4.125, 2.079, (1.497, 81.6)),
        (-6.207, 0.1, None),
        (4.702, 1.0, (1.48749, 70.4)),
        (7.332, 0.7, (2.00069, 25.5)),  # 15
        (3.089, d16, None),
        (18.0, 1.1, (1.54358, 55.7)),
        (-29.899, d18, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 0.51, None),  # 20
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d22, None),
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
