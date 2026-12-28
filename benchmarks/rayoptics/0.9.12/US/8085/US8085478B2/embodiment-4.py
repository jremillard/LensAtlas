"""US8085478B2/embodiment-4: zoom lens, 7 elements, 4.44 to 19.85 mm, f/2.83 to 6.1. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (4.44, 2.83, 36.89, 14.12, 3.33, 4.22),
    2: (7.43, 3.86, 27.54, 7.23, 7.13, 4.15),
    3: (19.85, 6.1, 11.05, 0.8, 22.46, 3.92),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-49.113, 9.27734e-05, 2.92261e-06, -8.67939e-08, 5.40258e-10),
    2: (-2.36588, 1.34626e-03, -2.27576e-05, 9.4391e-07, -1.87509e-08),
    5: (-0.255556, -3.61259e-04, -7.9165e-06, 4.71901e-07, -3.04645e-08),
    13: (-408.129, 4.18136e-04, -3.33793e-05, 1.21214e-06, -1.8308e-08),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-20.005, 1.05, (1.83, 42)),  # 1
        (7.031, 2.02, None),
        (11.901, 1.7, (1.92286, 18.9)),
        (35.445, d4, None),
        (5.46, 1.56, (1.83, 42)),  # 5
        (2137.403, 0.2, None),
        (7.682, 1.1, (1.6968, 55.5)),
        (-41.26, 0.4, (1.80518, 25.4)),
        (3.553, 0.82, None),
        (25.89, 0.9, (1.6968, 55.5)),  # 10
        (-57.751, 0.5, None),
        (0.0, d12, None),  # 12: stop
        (45.596, 1.7, (1.6935, 53.2)),
        (-15.839, d14, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
