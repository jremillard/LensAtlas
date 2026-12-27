"""US8564711B2/example-7: zoom lens, 11 elements, 4.56 to 103.04 mm, f/2.84 to 7.02. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d18, d20, d22
    1: (4.56, 2.84, 44.24, 0.3, 20.43, 3.87, 2.6, 4.35),
    2: (9.44, 3.78, None, 6.33, 13.26, 5.15, 6.99, 3.54),
    3: (20.67, 4.9, None, 14.07, 8.27, 7.29, 10.22, 2.58),
    4: (45.95, 5.97, None, 21.23, 4.18, 10.52, 11.11, 2.0),
    5: (103.04, 7.02, None, 27.14, 1.2, 11.05, 14.73, 2.07),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, 3.69e-05, -1.86e-07, -4.84e-08),
    10: (0.0, 1.1e-04, 1.79e-06, 0.0),
    14: (0.0, -1.79e-04, 8.63e-07, -2.36e-08),
    15: (0.0, 4.65e-04, 1.1e-06, 0.0),
    21: (0.0, -2.92e-04, -3.63e-06, 0.0),
    22: (0.0, 1.59e-04, -7.65e-06, 6.92e-08),
}  # fmt: skip


def rows(d6, d12, d18, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (52.186, 1.0, (1.90366, 31.32)),  # 1
        (28.821, 0.1, None),
        (28.348, 3.1, (1.497, 81.54)),
        (-153.555, 0.1, None),
        (23.685, 1.92, (1.59282, 68.63)),  # 5
        (65.789, d6, None),
        (38.971, 0.4, (1.883, 40.76)),
        (6.502, 3.43, None),
        (-10.164, 0.4, (1.7432, 49.34)),
        (22.372, 0.3, None),  # 10
        (15.124, 1.53, (1.94595, 17.98)),
        (0.0, d12, None),
        (0.0, 0.0, None),  # 13: stop
        (6.2, 1.92, (1.58313, 59.38)),
        (-742.942, 0.8, None),  # 15
        (16.607, 0.4, (1.91082, 35.25)),
        (4.618, 2.89, (1.51633, 64.14)),
        (-11.107, d18, None),
        (-54.409, 0.6, (1.55025, 62.06)),
        (7.651, d20, None),  # 20
        (97.373, 2.4, (1.497, 81.54)),
        (-9.604, d22, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 25
        (0.0, 0.37, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
