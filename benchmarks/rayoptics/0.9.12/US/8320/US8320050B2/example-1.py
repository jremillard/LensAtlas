"""US8320050B2/example-1: zoom lens, 12 elements, 17.64 to 39.05 mm, f/2.64 to 4.1. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d8, d13, d17, d22
    1: (17.64, 2.64, 50.8, 17.73, 1.24, 11.79, 39.97),
    2: (23.0, 3.04, 43.25, 9.75, 1.26, 8.5, 48.7),
    3: (39.05, 4.1, 28.99, 1.06, 5.84, 0.92, 64.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.573958, -3.31917e-06, -2.25126e-08, -3.99746e-11, 0.0),
    3: (0.0, -1.96859e-06, -1.73017e-08, 5.23762e-11, -1.1522e-15),
    7: (0.0, 3.98392e-06, 7.81336e-09, -6.88826e-11, 0.0),
    20: (0.0, -1.71627e-05, -1.36689e-08, -3.49811e-11, 3.08747e-13),
}  # fmt: skip


def rows(d8, d13, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (85.814, 3.5, (1.58313, 59.4)),  # 1
        (12.15, 12.84, None),
        (82.577, 1.07, (1.83481, 42.7)),
        (24.728, 1.76, None),
        (24.951, 7.72, (1.64769, 33.8)),  # 5
        (-84.939, 4.7, None),
        (-48.11, 1.8, (1.741, 52.6)),
        (791.37, d8, None),
        (31.901, 0.89, (1.90366, 31.3)),
        (19.866, 5.77, (1.497, 81.5)),  # 10
        (-50.208, 0.15, None),
        (37.448, 2.95, (1.6779, 55.3)),
        (-166.162, d13, None),
        (0.0, 1.46, None),  # 14: stop
        (-55.849, 0.9, (1.60311, 60.6)),  # 15
        (19.715, 1.73, (1.80809, 22.8)),
        (26.931, d17, None),
        (21.636, 6.77, (1.59282, 68.6)),
        (-31.62, 0.2, None),
        (-76.613, 0.84, (1.854, 40.4)),  # 20
        (16.324, 8.88, (1.48749, 70.2)),
        (-37.172, d22, None),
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
