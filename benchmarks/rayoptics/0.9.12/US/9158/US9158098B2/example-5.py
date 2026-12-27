"""US9158098B2/example-5: zoom lens, 12 elements, 4.55 to 174.88 mm, f/3.88 to 6.88. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d8, d14, d20, d22, d24
    1: (4.55, 3.88, 43.05, 0.41, 16.73, 0.8, 3.13, 9.05),
    2: (28.21, 5.0, None, 19.39, 6.27, 13.4, 4.51, 4.54),
    3: (174.88, 6.88, None, 28.29, 0.5, 6.83, 29.6, 1.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 4.85772e-04, -1.06983e-06, -4.38703e-07, 9.23372e-09),
    12: (0.0, 1.96415e-04, -1.07949e-05, 0.0, 0.0),
    16: (0.0, -3.22634e-04, -2.20402e-06, -1.74689e-08, -5.39377e-09),
    17: (0.0, 2.4492e-04, 0.0, 0.0, 0.0),
    23: (0.0, -2.72542e-04, -1.6619e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d14, d20, d22, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (81.806, 1.0, (1.91082, 35.25)),  # 1
        (36.191, 0.1, None),
        (37.061, 3.19, (1.497, 81.54)),
        (-498.419, 0.1, None),
        (35.0, 2.91, (1.456, 90.28)),  # 5
        (290.553, 0.1, None),
        (27.7, 3.0, (1.456, 90.28)),
        (114.422, d8, None),
        (-71.57, 0.4, (1.883, 40.76)),
        (7.63, 1.98, None),  # 10
        (-10.161, 0.45, (1.74156, 49.21)),
        (11.909, 0.69, None),
        (17.463, 1.5, (1.94595, 17.98)),
        (-43.852, d14, None),
        (0.0, 0.66, None),  # 15: stop
        (6.138, 2.46, (1.58313, 59.46)),
        (-96.248, 0.77, None),
        (20.534, 0.8, (1.91082, 35.25)),
        (4.64, 2.77, (1.48749, 70.23)),
        (-14.09, d20, None),  # 20
        (-105.171, 0.62, (1.51633, 64.14)),
        (15.733, d22, None),
        (66.048, 1.55, (1.4971, 81.56)),
        (-11.578, d24, None),
        (0.0, 1.0, (1.51633, 64.14)),  # 25
        (0.0, 0.4, None),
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
