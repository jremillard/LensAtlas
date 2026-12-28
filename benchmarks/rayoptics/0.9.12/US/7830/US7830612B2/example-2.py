"""US7830612B2/example-2: zoom lens, 15 elements, 4.79 to 92.89 mm, f/2.87 to 5.6. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d21, d24, d27
    1: (4.79, 2.87, 38.8, 0.94, 25.04, 11.13, 0.9, 1.02, 7.0),
    2: (15.11, 3.87, 14.29, 19.83, 9.01, 4.96, 3.9, 5.28, 11.41),
    3: (92.89, 5.6, 2.37, 45.8, 0.9, 1.09, 14.1, 7.65, 8.19),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.191328, -8.66915e-05, -5.46115e-07, 2.82575e-08, -1.01872e-09),
}  # fmt: skip


def rows(d5, d13, d14, d21, d24, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (74.617, 1.03, (1.8061, 33.3)),  # 1
        (37.299, 5.56, (1.497, 81.5)),
        (3046.357, 0.19, None),
        (39.377, 3.98, (1.60311, 60.6)),
        (205.617, d5, None),  # 5
        (45.387, 0.99, (1.883, 40.8)),
        (10.767, 2.51, None),
        (41.964, 1.02, (1.804, 46.6)),
        (9.99, 3.45, None),
        (-21.358, 1.02, (1.7495, 35.3)),  # 10
        (-105.249, 0.19, None),
        (22.078, 1.98, (1.92286, 18.9)),
        (-695.286, d13, None),
        (0.0, d14, None),  # 14: stop
        (12.158, 3.27, (1.58313, 59.4)),  # 15
        (-124.109, 1.53, None),
        (26.401, 1.48, (1.71999, 50.2)),
        (14.051, 1.8, None),
        (20.381, 1.91, (2.0033, 28.3)),
        (8.538, 2.0, (1.60311, 60.6)),  # 20
        (-35.125, d21, None),
        (36.376, 2.31, (1.80518, 25.4)),
        (26.373, 1.16, (1.60311, 60.6)),
        (14.969, d24, None),
        (15.688, 4.5, (1.58313, 59.4)),  # 25
        (-10.529, 1.56, (1.60342, 38)),
        (-35.467, d27, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 1.54, None),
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
