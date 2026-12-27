"""US9465204B2/example-1: zoom lens, 8 elements, 14.24 to 41.18 mm, f/3.6 to 5.8. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14
    1: (14.24, 3.596, 41.2, 18.7, 2.031, 7.849),
    2: (24.25, 4.418, None, 7.466, 5.615, 11.465),
    3: (41.18, 5.802, None, 0.5, 11.656, 15.372),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 5.7968e-05, 5.3399e-07, 4.2448e-08, 3.5914e-10, 1.8404e-12),
    8: (0.0, 1.7402e-04, -1.2118e-06, 1.1537e-07, -8.4375e-10, -2.0822e-11),
    12: (0.0, 6.3514e-05, 8.6302e-06, -4.8301e-07, 1.7306e-08, -2.6091e-11),
    13: (0.0, 1.3252e-03, -3.5798e-05, -6.7078e-07, 4.214e-08, 1.1014e-10),
    14: (0.0, 1.415e-03, -3.2179e-05, -7.7489e-07, 4.2602e-08, -2.5783e-11),
    15: (0.0, -7.3221e-05, 1.8445e-06, -8.7997e-09, -2.8574e-11, 2.2692e-13),
    16: (0.0, -4.0767e-05, 5.4018e-08, 1.9184e-08, -2.0974e-10, 6.4768e-13),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.501, 0.8, (1.7725, 49.6)),  # 1
        (11.209, 4.041, None),
        (-45.096, 0.7, (1.497, 81.54)),
        (23.551, 0.289, None),
        (16.607, 1.82, (2.001, 29.13)),  # 5
        (30.33, d6, None),
        (10.861, 2.248, (1.80139, 45.45)),
        (234.877, 0.539, None),
        (0.0, 1.1, None),  # 9: stop
        (903.915, 0.4, (1.6668, 33.05)),  # 10
        (7.093, 3.523, (1.497, 81.54)),
        (-19.0, d12, None),
        (-36.032, 0.6, (1.53071, 55.69)),
        (19.12, d14, None),
        (681.183, 4.279, (1.53071, 55.69)),  # 15
        (-19.776, 14.218, None),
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
