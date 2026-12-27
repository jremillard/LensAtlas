"""US10338361B2/example-2: zoom lens, 15 elements, 8.29 to 17.4 mm, f/2.9 to 4. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d8, d17, d20, d25, d27
    1: (8.2899, 2.90024, 53.058, 23.2565, 1.5, 8.4481, 1.0035, 13.797584),
    2: (11.4898, 3.60083, None, 11.6486, 3.8672, 6.084, 3.7871, 13.797455),
    3: (17.3997, 4.0006, None, 1.976, 7.4509, 2.4981, 9.9306, 13.796894),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-3.22406, 9.62901e-05, -1.09395e-06, 7.26659e-09, -2.73565e-11, 4.27081e-14),
    4: (-0.559666, -9.80031e-06, -1.57644e-06, 8.681e-09, -3.34196e-11, 0.0),
    9: (0.0, -1.08456e-05, 2.28455e-06, 3.00895e-08, 2.08854e-11, 0.0),
    10: (0.0, 6.74198e-05, 2.36085e-06, 2.17392e-08, 4.28066e-10, 0.0),
    21: (0.0, -5.28314e-06, 1.58289e-08, 1.1555e-09, -1.642e-11, 0.0),
    22: (0.0, 7.58409e-05, -1.29333e-07, 1.84938e-09, -2.08114e-11, 0.0),
}  # fmt: skip


def rows(d8, d17, d20, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.3219, 1.2, (1.8061, 33.3)),  # 1
        (17.3471, 3.4647, None),
        (15.8872, 1.5, (1.66955, 55.4)),
        (9.1697, 9.283, None),
        (-60.1249, 0.7, (1.497, 81.6)),  # 5
        (15.7073, 0.9284, None),
        (17.41, 7.0, (1.834, 37.3)),
        (54.0406, d8, None),
        (-92.8177, 2.1579, (1.80998, 40.9)),
        (-24.0578, 1.4431, None),  # 10
        (0.0, 1.9304, None),  # 11: stop
        (-100.3312, 4.1513, (1.84666, 23.8)),
        (-8.2798, 0.5, (2.001, 29.1)),
        (17.8991, 2.7322, (1.66998, 39.2)),
        (-20.7226, 0.3, None),  # 15
        (43.6835, 3.4113, (1.497, 81.6)),
        (-12.4247, d17, None),
        (-150.192, 2.2206, (1.94595, 18)),
        (-16.3995, 0.7, (1.84666, 23.8)),
        (27.1799, d20, None),  # 20
        (28.6586, 3.792, (1.58313, 59.4)),
        (-17.9075, 1.0176, None),
        (-31.3772, 0.5, (1.84666, 23.8)),
        (11.7645, 3.0771, (1.62041, 60.3)),
        (34.3329, d25, None),  # 25
        (38.1778, 2.5522, (1.94595, 18)),
        (-468.8233, d27, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
