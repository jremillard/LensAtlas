"""US11703669B2/example-9: zoom lens, 14 elements, 4.72 to 141.72 mm, f/2.06 to 4.64. RayOptics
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
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d11, d17, d22, d24, d27, d29
    1: (4.72, 2.06, 34.9, 0.55, 37.44, 13.1, 9.16, 4.53, 1.003025),
    2: (38.09, 4.06, None, 29.85, 8.15, 1.98, 10.87, 13.93, 0.996201),
    3: (141.72, 4.64, None, 37.17, 0.82, 0.49, 22.61, 3.69, 1.028712),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    12: (42.7341, -5.96989e-06, -4.15753e-07, -3.30553e-09, 0.0, 0.0, 0.0, -7.36108e-17),
    19: (0.0998217, -9.80035e-05, -4.79424e-07, -4.17413e-09, 0.0, 0.0, 0.0, -1.11387e-15),
    20: (35.0628, 4.72596e-05, 2.30156e-07, 1.61937e-09, 0.0, 0.0, 0.0, -8.86808e-16),
    25: (6.94502, -1.14919e-04, -1.20721e-06, -5.42754e-08, 0.0, 0.0, 0.0, -2.10388e-14),
}  # fmt: skip


def rows(d11, d17, d22, d24, d27, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (178.151, 1.76, (1.96752, 31.2)),  # 1
        (54.619, 7.14, (1.47736, 80.9)),
        (-223.893, 0.17, None),
        (59.107, 1.27, (1.963, 18.2)),
        (70.632, 0.17, None),  # 5
        (56.397, 3.79, (1.56395, 72.1)),
        (575.677, 0.17, None),
        (32.329, 1.01, (1.86095, 28.1)),
        (28.136, 0.17, None),
        (28.424, 4.98, (1.43421, 95.1)),  # 10
        (108.699, d11, None),
        (58.429, 0.52, (1.95375, 32.3)),
        (7.49, 4.93, None),
        (-12.352, 0.69, (1.69666, 55.5)),
        (28.192, 0.17, None),  # 15
        (20.971, 2.42, (1.95443, 17.9)),
        (-60.028, d17, None),
        (0.0, 1.32, None),  # 18: stop
        (10.539, 3.24, (1.53775, 74.7)),
        (-52.941, 1.69, None),  # 20
        (22.809, 1.62, (1.89004, 31.7)),
        (9.613, d22, None),
        (20.243, 3.66, (1.59515, 67.4)),
        (-172.843, d24, None),
        (17.87, 4.51, (1.55332, 71.7)),  # 25
        (-8.248, 4.52, (1.7282, 36.2)),
        (-26.364, d27, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, d29, None),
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
