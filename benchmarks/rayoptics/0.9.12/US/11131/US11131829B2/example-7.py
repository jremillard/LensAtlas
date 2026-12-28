"""US11131829B2/example-7: zoom lens, 19 elements, 15.51 to 130.98 mm, f/3.68 to 6.5. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d22, d25, d27, d34
    1: (15.51, 3.68, 39.97, 0.8, 20.44, 3.87, 1.2, 3.86, 1.2, 12.76),
    2: (45.0, 5.03, 16.89, 22.02, 6.65, 2.15, 2.92, 2.71, 2.35, 23.92),
    3: (130.98, 6.5, 5.95, 43.58, 1.17, 1.2, 3.87, 3.85, 1.2, 35.17),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -2.99366e-06, -6.88496e-08, 2.38004e-09, -2.25075e-11),
    22: (0.0, 1.75913e-05, -4.44467e-08, -2.41602e-10, 8.89749e-12),
    26: (0.0, -2.72887e-05, -4.11248e-08, -5.93343e-09, -1.30173e-10),
    27: (0.0, 2.13547e-05, 4.28197e-08, -1.1093e-08, -6.22477e-11),
}  # fmt: skip


def rows(d5, d13, d19, d22, d25, d27, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (86.487, 1.6, (1.95375, 32.3)),  # 1
        (45.458, 6.82, (1.497, 81.5)),
        (428.156, 0.15, None),
        (49.811, 5.59, (1.6968, 55.5)),
        (527.493, d5, None),  # 5
        (79.128, 1.0, (2.001, 29.1)),
        (12.802, 4.66, None),
        (-38.413, 0.8, (1.91082, 35.3)),
        (37.02, 0.25, None),
        (25.973, 4.72, (1.89286, 20.4)),  # 10
        (-26.884, 0.7, None),
        (-20.188, 1.0, (1.91082, 35.3)),
        (-66.336, d13, None),
        (0.0, 1.74, None),  # 14: stop
        (22.321, 2.11, (1.68893, 31.2)),  # 15
        (817.402, 0.15, None),
        (20.916, 3.09, (1.57501, 41.5)),
        (-21.606, 0.8, (1.7725, 49.6)),
        (26.44, d19, None),
        (23.697, 1.0, (1.78472, 25.7)),  # 20
        (12.718, 3.08, (1.58313, 59.4)),
        (-40.0, d22, None),
        (-41.886, 1.0, (1.74077, 27.8)),
        (14.194, 3.14, (1.65844, 50.9)),
        (-29.112, d25, None),  # 25
        (14.82, 3.12, (1.4971, 81.6)),
        (-99.89, d27, None),
        (35.562, 0.7, (1.834, 37.2)),
        (11.856, 2.47, None),
        (-34.612, 4.6, (1.5927, 35.3)),  # 30
        (-9.13, 0.8, (1.7725, 49.6)),
        (287.83, 0.15, None),
        (39.508, 2.9, (1.89286, 20.4)),
        (3118.991, d34, None),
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
