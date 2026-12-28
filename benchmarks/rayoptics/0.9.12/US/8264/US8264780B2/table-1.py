"""US8264780B2/table-1: zoom lens, 9 elements, 3.67 to 43.99 mm, f/3.1 to 7.3. RayOptics 0.9.12.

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
    1: (3.67, 3.1, 42.8, 0.5, 10.046, 2.0, 2.354, 0.589),
    2: (14.21, 5.1, 10.9, 10.955, 4.242, 8.466, 1.375, 0.590492),
    3: (43.99, 7.3, 3.6, 17.063, 0.5, 14.751, 2.0, 0.582844),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -1.221e-03, 1.181e-05, -1.633e-06, -1.16e-06),
    10: (0.0, -1.298e-03, 1.286e-04, -2.066e-05, 0.0),
    12: (-1.0, -9.3e-04, 1.325e-04, 2.237e-05, 0.0),
    13: (0.0, 6.02e-04, 1.132e-04, 2.562e-05, 0.0),
    17: (0.0, 1.076e-03, -5.826e-05, 4.196e-06, -2.137e-07),
    18: (0.0, 1.437e-03, -1.688e-04, 1.458e-05, -5.809e-07),
}  # fmt: skip


def rows(d4, d10, d16, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (15.396, 0.75, (1.92286, 20.9)),  # 1
        (12.536, 0.38, None),
        (13.919, 2.743, (1.59282, 68.6)),
        (-485.244, d4, None),
        (-272.42, 0.55, (1.83481, 42.7)),  # 5
        (4.632, 1.377, None),
        (94.355, 0.5, (1.755, 52.3)),
        (5.257, 0.1, None),
        (4.828, 1.389, (1.82115, 24.1)),
        (19.861, d10, None),  # 10
        (0.0, 0.15, None),  # 11: stop
        (4.152, 1.188, (1.497, 81.6)),
        (-7.828, 0.1, None),
        (3.084, 0.929, (1.48749, 70.4)),
        (6.818, 0.699, (1.90366, 31.3)),  # 15
        (2.384, d16, None),
        (18.0, 1.383, (1.54358, 55.7)),
        (-20.999, d18, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 0.56, None),  # 20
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
