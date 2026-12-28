"""US8649105B2/example-2: zoom lens, 13 elements, 6.48 to 8.68 mm, f/3.48 to 4.06. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d24, d26, d28
    1: (6.48, 3.48, 29.07, 0.75, 10.82, 13.46, 2.52, 7.59, 8.8),
    2: (21.19, 4.99, 10.36, 7.57, 5.34, 2.63, 13.34, 5.77, 10.63),
    3: (61.49, 5.74, 3.61, 15.31, 0.79, 0.44, 15.54, 10.16, 6.24),
    4: (55.37, 5.51, 4.0, 14.87, 1.04, 0.43, 15.55, 8.26, 8.14),
    5: (8.68, 4.06, 24.05, 1.54, 9.79, 10.33, 5.65, 9.57, 6.83),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-0.128711, -1.40311e-05, -4.83079e-07, 0.0),
    16: (-0.609172, -3.96922e-05, 2.92135e-08, -1.13412e-09),
    17: (-0.689933, 2.56587e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d15, d24, d26, d28):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (37.973, 1.2, (1.84666, 23.9)),  # 1
        (21.912, 3.75, (1.48749, 70.2)),
        (50000.0, 0.1, None),
        (21.042, 2.3, (1.6968, 55.5)),
        (97.541, d5, None),  # 5
        (569.747, 1.05, (1.85135, 40.1)),
        (7.49, 3.88, None),
        (-15.594, 0.6, (1.713, 53.9)),
        (39.087, 0.1, None),
        (20.359, 1.85, (1.94595, 18)),  # 10
        (-86.093, d11, None),
        (0.0, 8.5, (1.834, 37.2)),
        (0.0, 1.4, None),
        (-11.967, 0.6, (1.51633, 64.1)),
        (-18.11, d15, None),  # 15
        (9.944, 2.5, (1.55332, 71.7)),
        (-36.069, 1.5, None),
        (0.0, 1.0, None),  # 18: stop
        (12.222, 0.6, (1.84666, 23.9)),
        (7.719, 1.3, None),  # 20
        (18.265, 2.1, (1.48749, 70.2)),
        (-12.411, 0.6, (1.7725, 49.6)),
        (-25.912, 0.3, None),
        (0.0, d24, None),
        (-32.69, 0.7, (1.48749, 70.2)),  # 25
        (32.69, d26, None),
        (16.906, 2.0, (1.48749, 70.2)),
        (-38.134, d28, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 1.0, None),  # 30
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
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
