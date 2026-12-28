"""US11009677B2/embodiment-1: zoom lens, 12 elements, 5.34 to 114.77 mm, f/1.65 to 3.71. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d20, d22
    1: (5.34, 1.65, 36.86, 0.6, 31.04, 9.92, 3.58, 2.38),
    2: (43.72, 3.3, 5.23, 24.8, 6.85, 2.4, 7.03, 6.45),
    3: (114.77, 3.71, 2.0, 30.84, 0.8, 0.6, 2.27, 13.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-1.83932, 1.13163e-04, -4.26087e-07, 4.40683e-09, -3.84758e-11),
    19: (1.35935, -3.16271e-04, -2.23477e-06, -2.2502e-07, 0.0),
    20: (0.0, -3.62501e-04, -4.73602e-06, -1.09879e-07, -3.13085e-09),
}  # fmt: skip


def rows(d5, d13, d14, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (59.142, 1.5, (1.85478, 24.8)),  # 1
        (30.477, 6.95, (1.497, 81.5)),
        (719.759, 0.15, None),
        (32.916, 3.84, (1.83481, 42.7)),
        (131.359, d5, None),  # 5
        (93.715, 0.9, (1.91082, 35.3)),
        (9.746, 3.99, None),
        (43.827, 0.7, (1.83481, 42.7)),
        (21.449, 2.51, None),
        (-32.227, 0.65, (1.7725, 49.6)),  # 10
        (38.138, 0.15, None),
        (22.476, 2.28, (1.95906, 17.5)),
        (-370.085, d13, None),
        (0.0, d14, None),  # 14: stop
        (10.918, 4.15, (1.6935, 53.2)),  # 15
        (203.15, 4.43, None),
        (8.385, 0.6, (1.95906, 17.5)),
        (5.568, 3.61, None),
        (12.503, 3.4, (1.4971, 81.6)),
        (-15.263, d20, None),  # 20
        (-34.076, 0.5, (1.95375, 32.3)),
        (16.649, d22, None),
        (22.825, 1.99, (2.001, 29.1)),
        (-37.175, 2.58, None),
        (0.0, 1.72, (1.51633, 64.1)),  # 25
        (0.0, 2.0, None),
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
