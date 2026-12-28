"""US8264780B2/table-9: zoom lens, 9 elements, 4 to 38.4 mm, f/3.2 to 6. RayOptics 0.9.12.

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
    1: (4.0, 3.2, 42.0, 0.5, 9.585, 2.205, 2.614, 0.592702),
    2: (14.2, 5.4, 12.5, 8.269, 3.785, 9.608, 2.997, 0.601828),
    3: (38.4, 6.0, 4.7, 17.328, 1.05, 11.936, 2.3, 0.606661),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -1.061e-03, -1.085e-04, 8.721e-06, -1.398e-06),
    10: (0.0, -1.595e-03, 3.691e-05, -1.425e-05, 0.0),
    12: (-1.0, -7.46e-04, -5.929e-05, 6.668e-05, 0.0),
    13: (0.0, 6.823e-04, -4.934e-05, 6.107e-05, 0.0),
    17: (0.0, 7.206e-04, 9.302e-06, -1.479e-05, 5.324e-07),
    18: (0.0, 1.046e-03, -8.29e-05, -8.479e-06, 3.582e-07),
}  # fmt: skip


def rows(d4, d10, d16, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (15.184, 0.75, (1.92286, 20.9)),  # 1
        (12.402, 0.418, None),
        (14.142, 2.407, (1.59282, 68.6)),
        (-256.686, d4, None),
        (0.0, 0.5, (1.8042, 46.5)),  # 5
        (4.448, 1.217, None),
        (14.565, 0.5, (1.72916, 54.7)),
        (4.66, 0.1, None),
        (4.316, 1.328, (1.82115, 24.1)),
        (9.493, d10, None),  # 10
        (0.0, 0.15, None),  # 11: stop
        (4.723, 1.164, (1.497, 81.6)),
        (-8.136, 0.1, None),
        (2.734, 1.041, (1.48749, 70.4)),
        (5.493, 0.5, (1.90366, 31.3)),  # 15
        (2.261, d16, None),
        (18.0, 1.561, (1.54358, 55.7)),
        (-14.509, d18, None),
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
