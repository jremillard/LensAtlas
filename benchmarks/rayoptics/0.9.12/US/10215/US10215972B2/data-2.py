"""US10215972B2/data-2: zoom lens, 17 elements, 18.56 to 145.41 mm, f/3.6 to 6.49. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d18, d21, d24, d27, d29
    1: (18.56, 3.6, 36.35, 0.6, 24.58, 2.75, 1.54, 1.4, 12.39, 0.8),
    2: (48.87, 5.56, 15.62, 15.03, 9.87, 2.3, 1.99, 3.27, 10.52, 16.44),
    3: (145.41, 6.49, 5.37, 39.5, 1.94, 2.95, 1.34, 1.4, 12.39, 26.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -3.7087e-05, -9.063e-08, 1.50901e-09, 8.60362e-12),
    16: (0.0, 4.21568e-05, -3.28652e-08, 2.46762e-09, 5.11535e-12),
    28: (0.0, -4.90424e-05, -2.47272e-07, 3.25583e-09, 0.0),
    29: (0.0, -4.47195e-05, -1.49024e-07, 2.9348e-09, -9.51658e-12),
}  # fmt: skip


def rows(d5, d13, d18, d21, d24, d27, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (98.04, 1.6, (1.91082, 35.3)),  # 1
        (49.07, 5.79, (1.497, 81.5)),
        (-423.769, 0.15, None),
        (45.509, 4.82, (1.59522, 67.7)),
        (332.437, d5, None),  # 5
        (86.952, 1.1, (1.95375, 32.3)),
        (13.484, 5.75, None),
        (-31.46, 0.8, (1.7725, 49.6)),
        (70.614, 0.15, None),
        (28.24, 4.95, (1.84666, 23.9)),  # 10
        (-32.556, 0.7, None),
        (-21.847, 0.85, (1.6968, 55.5)),
        (-120.0, d13, None),
        (0.0, 0.7, None),  # 14: stop
        (13.204, 4.34, (1.58313, 59.4)),  # 15
        (-61.87, 0.99, None),
        (25.887, 1.13, (1.83481, 42.7)),
        (12.752, d18, None),
        (23.617, 0.6, (1.90366, 31.3)),
        (12.334, 3.07, (1.6968, 55.5)),  # 20
        (-186.31, d21, None),
        (-407.535, 3.18, (1.51633, 64.1)),
        (-11.485, 0.79, (2.00069, 25.5)),
        (-16.338, d24, None),
        (69.672, 1.63, (1.89286, 20.4)),  # 25
        (-69.673, 0.7, (1.74951, 35.3)),
        (15.57, d27, None),
        (-13.58, 1.8, (1.5316, 55.8)),
        (-20.993, d29, None),
        (-66.048, 2.96, (1.762, 40.1)),  # 30
        (-31.014, 10.65, None),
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
