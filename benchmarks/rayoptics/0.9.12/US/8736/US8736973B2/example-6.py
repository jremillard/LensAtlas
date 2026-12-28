"""US8736973B2/example-6: zoom lens, 7 elements, 6.13 to 23.4 mm, f/2.06 to 5.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d14, d16
    1: (6.13, 2.06, 33.59, 18.8, 2.24, 4.53),
    2: (14.75, 3.58, 17.41, 4.84, 12.22, 4.49),
    3: (23.4, 5.12, 11.18, 1.18, 22.19, 4.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -4.70631e-05, 1.04642e-06, -2.77812e-09, -3.1245e-11),
    2: (-2.61951, 6.42753e-04, -8.02703e-06, 1.75321e-07, -1.54094e-09),
    7: (-0.338492, -1.1718e-04, -4.31284e-07, -1.44974e-08, -6.2805e-10),
    8: (550.89, -5.14414e-06, 1.13152e-06, -2.0719e-08, -9.79771e-10),
    12: (-0.23799, 4.47095e-06, -2.0043e-06, -3.45766e-07, 5.64188e-09),
    13: (849.156, -2.73845e-06, 1.16882e-06, -6.21929e-07, 4.25622e-09),
}  # fmt: skip


def rows(d4, d14, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (22080.328, 1.3, (1.84954, 40.1)),  # 1
        (6.97, 2.39, None),
        (12.662, 2.05, (1.92286, 18.9)),
        (29.003, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (0.0, 0.2, None),
        (7.357, 2.7, (1.76414, 49)),
        (234.691, 0.2, None),
        (8.484, 1.6, (1.883, 40.8)),
        (15.418, 0.4, (2.0196, 21.5)),  # 10
        (4.803, 3.27, None),
        (21.066, 1.6, (1.883, 40.8)),
        (355.151, 0.6, None),
        (0.0, d14, None),
        (20.352, 1.8, (1.60311, 60.6)),  # 15
        (-679.196, d16, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 0.72, None),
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
