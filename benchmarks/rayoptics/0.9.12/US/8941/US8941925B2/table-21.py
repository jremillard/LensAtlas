"""US8941925B2/table-21: zoom lens, 13 elements, 4.6 to 131.65 mm, f/3.4 to 5.7. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d20, d22, d24, d26
    1: (4.6, 3.4, 40.2, 0.5, 20.235, 2.758, 2.8, 4.553, 1.124902),
    2: (24.61, 5.2, 9.0, 21.193, 6.411, 6.191, 3.689, 9.742, 1.122004),
    3: (131.65, 5.7, 1.7, 36.969, 0.595, 2.153, 14.7, 6.46, 1.116893),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -8.226e-04, -4.248e-06, 2.355e-06, -7.956e-08),
    9: (0.0, -7.621e-04, 8.735e-06, 2.04e-06, -7.203e-08),
    14: (-1.0, -1.168e-04, -9.074e-06, 4.438e-08, -6.724e-08),
    15: (0.0, -2.755e-04, 3.132e-06, -1.749e-06, 0.0),
    19: (0.0, 2.355e-04, 4.099e-05, 9.986e-07, 0.0),
    20: (0.0, 3.069e-04, 2.513e-05, 2.058e-06, 0.0),
    21: (0.0, -2.564e-04, 1.422e-04, -1.086e-05, 1.806e-07),
    22: (0.0, -1.886e-04, 1.147e-04, -6.573e-06, 0.0),
    23: (0.0, -5.074e-05, 3.754e-06, -7.97e-07, 9.041e-09),
    24: (0.0, -6.235e-05, 1.314e-06, -9.75e-07, 1.582e-08),
}  # fmt: skip


def rows(d5, d12, d20, d22, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (49.106, 1.2, (1.834, 37.3)),  # 1
        (25.975, 3.867, (1.437, 95.1)),
        (2072.123, 0.1, None),
        (27.591, 2.923, (1.59282, 68.6)),
        (205.675, d5, None),  # 5
        (23.356, 0.7, (1.8042, 46.5)),
        (5.248, 3.145, None),
        (-14.217, 0.8, (1.75501, 51.2)),
        (17.035, 0.4, None),
        (13.816, 0.6, (1.82999, 45.3)),  # 10
        (10.856, 1.599, (1.92286, 20.9)),
        (87.793, d12, None),
        (0.0, 0.0, None),  # 13: stop
        (6.689, 2.716, (1.58313, 59.5)),
        (-26.365, 0.1, None),  # 15
        (10.366, 1.561, (1.57146, 57.7)),
        (-15.782, 0.5, (1.91082, 35.2)),
        (5.847, 0.643, None),
        (11.048, 1.591, (1.58313, 59.5)),
        (-11.623, d20, None),  # 20
        (-24.619, 0.8, (1.75501, 51.2)),
        (23.629, d22, None),
        (11.863, 2.2, (1.54358, 55.7)),
        (173.559, d24, None),
        (0.0, 0.8, (1.5168, 64.2)),  # 25
        (0.0, d26, None),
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
