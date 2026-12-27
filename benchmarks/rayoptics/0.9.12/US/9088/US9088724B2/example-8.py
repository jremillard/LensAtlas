"""US9088724B2/example-8: zoom lens, 11 elements, 4.55 to 87.83 mm, f/3.07 to 6.72. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d18, d20, d22
    1: (4.55, 3.07, 40.91, 0.34, 21.76, 2.09, 1.5, 4.11),
    2: (19.86, 5.13, None, 12.88, 6.96, 4.47, 8.64, 2.6),
    3: (87.83, 6.72, None, 27.24, 0.1, 4.86, 13.84, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -9.99155e-06, 2.07988e-09, 0.0),
    4: (0.0, -5.70393e-07, 3.98849e-08, 0.0),
    7: (0.0, -4.46296e-05, 1.37943e-06, 0.0),
    8: (0.0, -1.23087e-04, 1.7402e-06, 0.0),
    12: (0.0, -2.91745e-04, -4.15026e-07, 3.9439e-09),
    13: (0.0, 4.23024e-04, 6.65256e-07, 3.11395e-08),
    22: (0.0, 3.90756e-04, -4.28271e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d18, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.128, 1.0, (1.90366, 31.32)),  # 1
        (18.091, 0.1, None),
        (16.314, 3.9, (1.497, 81.54)),
        (-103.977, d4, None),
        (-148.933, 0.5, (2.001, 29.13)),  # 5
        (6.961, 2.46, None),
        (-10.446, 0.5, (1.72903, 54.04)),
        (127.312, 0.14, None),
        (27.188, 1.99, (1.94595, 17.98)),
        (-24.426, d10, None),  # 10
        (0.0, 0.66, None),  # 11: stop
        (6.246, 2.2, (1.58313, 59.38)),
        (-25.432, 0.32, None),
        (12.829, 1.64, (1.58913, 61.14)),
        (-68.791, 0.5, (1.91082, 35.25)),  # 15
        (4.508, 0.13, None),
        (4.806, 2.29, (1.51633, 64.14)),
        (-11.91, d18, None),
        (-43.457, 0.52, (1.5311, 55.91)),
        (5.682, d20, None),  # 20
        (106.839, 2.35, (1.5311, 55.91)),
        (-9.301, d22, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 25
        (0.0, 0.53, None),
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
