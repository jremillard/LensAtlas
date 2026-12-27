"""US9019622B2/example-2: zoom lens, 13 elements, 4.407 to 176.3 mm, f/2.9 to 6.04. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d20, d23, d27
    1: (4.4075, 2.89643, 44.15746, 0.90012, 34.0504, 7.19867, 5.72495, 0.530021),
    2: (15.7, 3.94568, None, 21.69453, 12.025, 7.65855, 15.19748, 0.530065),
    3: (47.60001, 4.74158, None, 43.46351, 5.16835, 5.82774, 23.65739, 0.530134),
    4: (176.30006, 6.03502, None, 57.97998, 1.84997, 34.38309, 3.04053, 0.53087),
}

ASPHERES = {  # surface: K, A4, A6
    14: (-0.7992, 2.04962e-05, 0.0),
    15: (0.0, 8.40989e-05, -3.91763e-07),
}  # fmt: skip


def rows(d5, d12, d20, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (73.7491, 1.8, (1.91082, 35.25)),  # 1
        (47.1251, 6.0, (1.437, 95)),
        (-279.6405, 0.2, None),
        (43.6242, 3.8, (1.49782, 82.57)),
        (204.4046, d5, None),  # 5
        (206.9524, 1.1, (1.90265, 35.73)),
        (8.1853, 4.5, None),
        (-42.0468, 0.9, (1.788, 47.35)),
        (44.8258, 0.2, None),
        (14.8008, 4.6, (1.80518, 25.45)),  # 10
        (-13.4995, 1.0, (1.883, 40.66)),
        (42.6389, d12, None),
        (0.0, 0.75, None),  # 13: stop
        (10.5856, 2.3, (1.59201, 67.05)),
        (-31.9516, 0.2, None),  # 15
        (8.3719, 2.4, (1.49782, 82.57)),
        (366.3843, 1.0, (1.834, 37.18)),
        (6.8715, 1.4, None),
        (-22.1431, 1.5, (1.49782, 82.57)),
        (-12.8809, d20, None),  # 20
        (16.4211, 1.8, (1.58913, 61.22)),
        (-247.3838, 0.8, (1.80518, 25.45)),
        (64.4981, d23, None),
        (0.0, 0.21, (1.5168, 63.88)),
        (0.0, 0.39, None),  # 25
        (0.0, 0.5, (1.5168, 63.88)),
        (0.0, d27, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
